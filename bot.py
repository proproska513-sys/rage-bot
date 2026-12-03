import os
import time
import threading
import requests
from http.server import HTTPServer, BaseHTTPRequestHandler

TOKEN = os.environ.get("BOT_TOKEN", "").strip()
API = "https://api.telegram.org/bot" + TOKEN + "/"


class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")

    def log_message(self, *a):
        pass


def call(method, data):
    try:
        r = requests.post(API + method, json=data, timeout=30).json()
        print(method, r.get("ok"), r if not r.get("ok") else "", flush=True)
        return r
    except Exception as e:
        print("EXC", method, repr(e), flush=True)
        return {}


def loop():
    print("TOKEN SET:", bool(TOKEN), flush=True)
    print("getMe:", call("getMe", {}), flush=True)
    call("deleteWebhook", {"drop_pending_updates": True})
    off = 0
    while True:
        r = call("getUpdates", {"offset": off, "timeout": 10})
        for u in r.get("result", []):
            off = u["update_id"] + 1
            m = u.get("message")
            if m:
                call("sendMessage", {"chat_id": m["chat"]["id"], "text": "Бот работает ✅"})
        time.sleep(1)


threading.Thread(target=loop).start()
HTTPServer(("0.0.0.0", int(os.environ.get("PORT", 8080))), H).serve_forever()
