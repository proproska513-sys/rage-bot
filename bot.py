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
FANCY = os.environ.get("FANCY", "1") == "1"
MARKUP = int(os.environ.get("MARKUP", "20"))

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
    post("sendMessage",
