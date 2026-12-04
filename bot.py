import os
import re
import time
import random
import threading
import requests
from http.server import HTTPServer, BaseHTTPRequestHandler


def env_float(name, default):
    try:
        return float(os.environ.get(name, "") or default)
    except Exception:
        return default


TOKEN = os.environ.get("BOT_TOKEN", "").strip()
ADM = "mandrusya"
API = "https://api.telegram.org/bot" + TOKEN + "/"
CPAY = os.environ.get("CPAY", "")
MONO_PERS = os.environ.get("MONO_PERS", "").strip()
MONO_CARD = os.environ.get("MONO_CARD", "").strip()
ADMIN_ID = int(os.environ.get("ADMIN_ID", "8450729808"))
FANCY = os.environ.get("FANCY", "1") == "1"
USDT_UAH = env_float("USDT_UAH", 45.6)
ICON_STARS = os.environ.get("ICON_STARS", "5447644880824181073")
ICON_PREMIUM = os.environ.get("ICON_PREMIUM", "5372981976804366741")
ORDER_TTL = 3600
CHECK_EVERY = 20

ST = {}
ORD = {}
USED = set()
MC = {"ts": 0, "tx": []}
LOCK = threading.Lock()
SESS = requests.Session()


def log(*a):
    print(*a, flush=True)


class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")

    def do_HEAD(self):
        self.send_response(200)
        self.end_headers()

    def log_message(self, *a):
        pass


ICON_KEYS = ("icon_custom_emoji_id",)
ALL_KEYS = ("style", "icon_custom_emoji_id")


def strip_keys(o, keys):
    if isinstance(o, dict):
        return {k: strip_keys(v, keys) for k, v in o.items() if k not in keys}
    if isinstance(o, list):
        return [strip_keys(x, keys) for x in o]
    return o


def degrade(d, keys):
    d2 = dict(d)
    if "reply_markup" in d2:
        d2["reply_markup"] = strip_keys(d2["reply_markup"], keys)
    pat = r"<tg-emoji[^>]*>(.*?)</tg-emoji>"
    if "text" in d2:
        d2["text"] = re.sub(pat, r"\1", d2["text"])
    return d2


def raw(m, d, timeout):
    return SESS.post(API + m, json=d, timeout=timeout).json()


def post(m, d, timeout=15):
    try:
        if m != "sendMessage":
            r = raw(m, d, timeout)
            if not r.get("ok"):
                log("TG ERROR", m, r)
            return r
        steps = [d, degrade(d, ICON_KEYS), degrade(d, ALL_KEYS)]
        if not FANCY:
            steps = [degrade(d, ALL_KEYS)]
        r = {}
        for i, dd in enumerate(steps):
            r = raw(m, dd, timeout)
            if r.get("ok"):
                if i > 0 and FANCY:
                    log("SENT WITH FALLBACK LEVEL", i)
                return r
            log("TG ERROR", m, "level", i, r)
            if r.get("error_code") != 400:
                break
        return r
    except Exception as e:
        log("POST EXC", m, repr(e))
        return {}


def send(c, t, k=None):
    d = {"chat_id": c, "text": t, "parse_mode": "HTML"}
    if k:
        d["reply_markup"] = k
    post("sendMessage", d)


def bt(t, st, i=None):
    b = {"text": t, "style": st}
    if i:
        b["icon_custom_emoji_id"] = i
    return b


def kb(rows):
    return {"keyboard": rows, "resize_keyboard": True}


P = "primary"
S = "success"
D = "danger"
BAG = "5249495100039390600"
BACK = "⬅️ В главное меню 🏠"
BACKB = {"text": BACK, "style": "danger"}

b1 = bt("ТГ Звёзды", P, ICON_STARS)
b2 = bt("Telegram Premium", S, ICON_PREMIUM)
b3 = bt("Поддержка", D, "5193180261948339126")
M_KB = kb([[b1, b2], [b3]])

B_KB = kb([[BACKB]])

s1 = bt("50 Stars — 38 грн", P, BAG)
s2 = bt("100 Stars — 76 грн", P, BAG)
s3 = bt("250 Stars — 190 грн", S, BAG)
s4 = bt("500 Stars — 380 грн", S, BAG)
s5 = bt("1000 Stars — 760 грн", S, BAG)
S_KB = kb([[s1, s2], [s3, s4], [s5], [BACKB]])

p1 = bt("3 МЕСЯЦА — 590 ГРН", P, "5465665476971471368")
p2 = bt("6 МЕСЯЦЕВ — 790 ГРН", S, "5372981976804366741")
p3 = bt("1 ГОД — 1430 ГРН", S, "5424972470023104089")
P_KB = kb([[p1, p2], [p3], [BACKB]])

HEAD = '<tg-emoji emoji-id="5368324170671202286">⚡️</tg-emoji>'
L = []
L.append(HEAD + " <b>RAGE STORE // DIGITAL MARKET</b>")
L.append("Оплата 24/7 (Monobank + CryptoBot).")
L.append("")
L.append("⭐️ <b>Stars</b> • 👑 <b>Premium</b>")
L.append("🆘 Админ: @" + ADM)
L.append("⬇️ <i>Выбери раздел
