import os
import re
import time
import random
import threading
import requests
from http.server import HTTPServer, BaseHTTPRequestHandler

TOKEN = os.environ.get("BOT_TOKEN", "")
ADM = "mandrusya"
API = "https://api.telegram.org/bot" + TOKEN + "/"
CPAY = os.environ.get("CPAY", "")
MONO_PERS = os.environ.get("MONO_PERS", "")
MONO_CARD = os.environ.get("MONO_CARD", "НЕ ЗАДАНА")
ADMIN_ID = int(os.environ.get("ADMIN_ID", "8450729808"))

ST = {}
ORD = {}
MC = {"ts": 0, "tx": []}
PC = {}
SESS = requests.Session()


def log(*a):
    print(*a, flush=True)


class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")

    def log_message(self, *a):
        pass


def strip_fancy(o):
    if isinstance(o, dict):
        bad = ("style", "icon_custom_emoji_id")
        return {k: strip_fancy(v) for k, v in o.items() if k not in bad}
    if isinstance(o, list):
        return [strip_fancy(x) for x in o]
    return o


def post(m, d):
    try:
        r = SESS.post(API + m, json=d, timeout=15).json()
        if not r.get("ok"):
            log("TG ERROR", m, r)
            if m == "sendMessage" and r.get("error_code") == 400:
                d2 = dict(d)
                if "reply_markup" in d2:
                    d2["reply_markup"] = strip_fancy(d2["reply_markup"])
                pat = r"<tg-emoji[^>]*>(.*?)</tg-emoji>"
                d2["text"] = re.sub(pat, r"\1", d2.get("text", ""))
                r = SESS.post(API + m, json=d2, timeout=15).json()
                if not r.get("ok"):
                    log("TG ERROR RETRY", m, r)
        return r
    except Exception as e:
        log("POST EXC", m, e)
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


BAG = "5249495100039390600"
BACK = "⬅️ В главное
