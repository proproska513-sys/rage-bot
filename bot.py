import os
import re
import time
import random
import threading
import requests
from http.server import HTTPServer, BaseHTTPRequestHandler

TOKEN = os.environ.get("BOT_TOKEN", "").strip()
ADM = "mandrusya"
API = "https://api.telegram.org/bot" + TOKEN + "/"
CPAY = os.environ.get("CPAY", "")
MONO_PERS = os.environ.get("MONO_PERS", "")
MONO_CARD = os.environ.get("MONO_CARD", "НЕ ЗАДАНА")
ADMIN_ID = int(os.environ.get("ADMIN_ID", "8450729808"))
FANCY = os.environ.get("FANCY", "0") == "1"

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

    def do_HEAD(self):
        self.send_response(200)
        self.end_headers()

    def log_message(self, *a):
        pass


def strip_fancy(o):
    if isinstance(o, dict):
        bad = ("style", "icon_custom_emoji_id")
        return {k: strip_fancy(v) for k, v in o.items() if k not in bad}
    if isinstance(o, list):
        return [strip_fancy(x) for x in o]
    return o


def plain(d):
    d2 = dict(d)
    if "reply_markup" in d2:
        d2["reply_markup"] = strip_fancy(d2["reply_markup"])
    pat = r"<tg-emoji[^>]*>(.*?)</tg-emoji>"
    if "text" in d2:
        d2["text"] = re.sub(pat, r"\1", d2["text"])
    return d2


def post(m, d, timeout=15):
    try:
        if m == "sendMessage" and not FANCY:
            d = plain(d)
        r = SESS.post(API + m, json=d, timeout=timeout).json()
        if not r.get("ok"):
            log("TG ERROR", m, r)
            if m == "sendMessage" and r.get("error_code") == 400:
                r = SESS.post(API + m, json=plain(d), timeout=timeout).json()
                if not r.get("ok"):
                    log("TG ERROR RETRY", m, r)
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


BAG = "5249495100039390600"
BACK = "⬅️ В главное меню 🏠"

M_KB = {"keyboard": [
    [bt("ТГ Звёзды", "primary", "5447644880824181073"),
     bt("Telegram Premium", "success", "5372981976804366741")],
    [bt("Подарки", "primary", "5280615440928758599"),
     bt("Эксклюзивные мишки", "success", "5393388014967735297")],
    [bt("NFT-подарки", "success", "5424972470023104089"),
     bt("Поддержка", "danger", "5193180261948339126")],
], "resize_keyboard": True}

B_KB = {"keyboard": [[{"text": BACK, "style": "danger"}]],
        "resize_keyboard": True}

S_KB = {"keyboard": [
    [bt("50 Stars — 38 грн", "primary", BAG),
