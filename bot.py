import os
import re
import sys
import json
import time
import random
import threading
import urllib.request
import urllib.error
from http.server import HTTPServer, BaseHTTPRequestHandler


def env_float(name, default):
    try:
        return float(os.environ.get(name, "") or default)
    except Exception:
        return default


def env_int(name, default):
    try:
        return int(str(os.environ.get(name, "")).strip() or default)
    except Exception:
        return default


TOKEN = os.environ.get("BOT_TOKEN", "").strip()
ADM = "mandrusya"
API = "https://api.telegram.org/bot" + TOKEN + "/"
CPAY = os.environ.get("CPAY", "").strip()
MONO_PERS = os.environ.get("MONO_PERS", "").strip()
MONO_CARD = os.environ.get("MONO_CARD", "").strip()
ADMIN_ID = env_int("ADMIN_ID", 8450729808)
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


def log(*a):
    print(*a, flush=True)


def http(method, url, data=None, headers=None, timeout=15):
    h = {"User-Agent": "Mozilla/5.0"}
    if headers:
        h.update(headers)
    body = None
    if data is not None:
        body = json.dumps(data).encode("utf-8")
        h["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=body, headers=h, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            txt = resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        txt = e.read().decode("utf-8", "replace")
    except Exception as e:
        log("HTTP EXC", method, url[:40], repr(e))
        return {}
    try:
        return json.loads(txt)
    except Exception:
        return {}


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


def
