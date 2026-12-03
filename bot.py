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


BAD_KEYS = ("style", "icon_custom_emoji_id")


def strip_fancy(o):
    if isinstance(o, dict):
        return {k: strip_fancy(v) for k, v in o.items() if k not in BAD_KEYS}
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
        r = SESS.post(API + m, json=d,
