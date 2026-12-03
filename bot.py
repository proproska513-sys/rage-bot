import os, re, time, random, threading, requests
from http.server import HTTPServer, BaseHTTPRequestHandler

TOKEN = os.environ.get("BOT_TOKEN", "")
ADM = "mandrusya"
API = f"https://api.telegram.org/bot{TOKEN}/"
CPAY = os.environ.get("CPAY", "")
MONO_PERS = os.environ.get("MONO_PERS", "")
MONO_CARD = os.environ.get("MONO_CARD", "НЕ ЗАДАНА")
CFG = {"adm": int(os.environ.get("ADMIN_ID", "8450729808"))}

ST, ORD, MC, PC = {}, {}, {"ts": 0, "tx": []}, {}
SESS = requests.Session()


# ---------- health-check сервер (для хостинга) ----------
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")

    def log_message(self, *a):
        pass


# ---------- Telegram API ----------
def strip_fancy(o):
    """Убирает style / icon_custom_emoji_id из клавиатур (запасной вариант)."""
    if isinstance(o, dict):
        return {k: strip_fancy(v) for k, v in o.items() if k not in ("style", "icon_custom_emoji_id")}
    if isinstance(o, list):
        return [strip_fancy(x) for x in o]
    return o


def post(m, d):
    try:
        r = SESS.post(API + m, json=d, timeout=15).json()
        if not r.get("ok"):
            print("TG ERROR", m, r, flush=True)
            # повтор без новых полей кнопок и без custom emoji
            if m == "sendMessage" and r.get("error_code") == 400:
                d2 = dict(d)
                if "reply_markup" in d2:
                    d2["reply_markup"] = strip_fancy(d2["reply_markup"])
                d2["text"] = re.sub(r"<tg-emoji[^>]*>(.*?)</tg-emoji>", r"\1", d2.get("text", ""))
                r = SESS.post(API + m, json=d2, timeout=15).json()
                if not r.get("ok"):
                    print("TG ERROR (retry)", m, r, flush=True)
        return r
    except Exception as e:
        print("POST
