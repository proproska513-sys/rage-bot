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
    return http("POST", API + m, d, None, timeout)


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
L.append("⬇️ <i>Выбери раздел внизу</i> ⬇️")
TXT = "\n".join(L)


def cpay(m, d):
    if not CPAY:
        return {}
    url = "https://pay.crypt.bot/api/" + m
    h = {"Crypto-Pay-API-Token": CPAY}
    return http("POST", url, d, h, 12)


def mono_refresh():
    now = int(time.time())
    if now - MC.get("ts", 0) < 62:
        return
    MC["ts"] = now
    u = "https://api.monobank.ua/personal/statement/0/" + str(now - 3600)
    r = http("GET", u, None, {"X-Token": MONO_PERS}, 10)
    if isinstance(r, list):
        MC["tx"] = r
    else:
        log("MONO ERROR", r)


def mono_match(kop, ts):
    if not MONO_PERS:
        return None
    mono_refresh()
    for x in MC.get("tx", []):
        if x.get("amount") != kop:
            continue
        if x.get("time", 0) < ts - 60:
            continue
        tid = x.get("id")
        if tid in USED:
            continue
        return tid
    return None


def crypto_paid(o):
    if not o.get("id"):
        return False
    r = cpay("getInvoices", {"invoice_ids": str(o["id"])})
    if isinstance(r, dict) and r.get("ok"):
        items = r.get("result", {}).get("items", [])
        if items and items[0].get("status") == "paid":
            return True
    return False


def is_paid(o):
    if crypto_paid(o):
        return True
    tid = mono_match(o.get("kop", 0), o.get("ts", 0))
    if tid:
        USED.add(tid)
        return True
    return False


def finalize(oid, o):
    o["done"] = True
    log("ORDER PAID", oid, o.get("t"))
    t1 = "✅ <b>ОПЛАТА ПОДТВЕРЖДЕНА!</b>\n"
    t2 = "📦 <b>" + o["t"] + "</b> для <code>" + o["u"] + "</code> в работе."
    send(o["c"], t1 + t2, M_KB)
    if ADMIN_ID:
        amount = "{:.2f}".format(o.get("kop", 0) / 100)
        n1 = "🔔 <b>НОВЫЙ ЗАКАЗ!</b>\n📦 <b>" + o["t"] + "</b> | "
        n2 = "<code>" + amount + "</code> грн | <code>" + o["u"] + "</code>"
        btn = {"text": "✅ ВЫДАНО", "callback_data": "done:" + oid}
        btn["style"] = "success"
        send(ADMIN_ID, n1 + n2, {"inline_keyboard": [[btn]]})


def settle(oid):
    with LOCK:
        o = ORD.get(oid)
        if not o or o.get("done"):
            return False
        if not is_paid(o):
            return False
        finalize(oid, o)
        return True


def pay_worker():
    while True:
        time.sleep(CHECK_EVERY)
        try:
            now = int(time.time())
            for oid in list(ORD.keys()):
                o = ORD.get(oid)
                if not o or o.get("done"):
                    continue
                if now - o.get("ts", 0) > ORDER_TTL:
                    continue
                settle(oid)
        except Exception as e:
            log("PAY WORKER EXC", repr(e))


def order(c, title, price, target):
    now = int(time.time())
    oid = str(c) + "_" + str(now)
    kop = random.randint(11, 89)
    req = {"asset": "USDT", "amount": str(round(price / USDT_UAH, 2))}
    req["description"] = title + " -> " + target
    r = cpay("createInvoice", req)
    inv = {}
    if isinstance(r, dict) and r.get("ok"):
        inv = r.get("result", {})
    o = {"c": c, "t": title, "p": price, "ts": now, "u": target}
    o["kop"] = price * 100 + kop
    o["id"] = inv.get("invoice_id")
    o["done"] = False
    ORD[oid] = o
    rows = []
    r1 = {"text": "ОПЛАТИТЬ ПЕРЕВОДОМ (КАРТА MONO)"}
    r1["callback_data"] = "card:" + oid
    r1["style"] = "success"
    r1["icon_custom_emoji_id"] = "4965219701572503640"
    rows.append([r1])
    if inv.get("bot_invoice_url"):
        r2 = {"text": "ОПЛАТИТЬ АВТОМАТОМ (CRYPTOBOT)"}
        r2["url"] = inv["bot_invoice_url"]
        r2["icon_custom_emoji_id"] = "5244571401070865140"
        rows.append([r2])
    r3 = {"text": "ПРОВЕРИТЬ ОПЛАТУ (MONO / CRYPTO)"}
    r3["callback_data"] = "chk:" + oid
    r3["style"] = "primary"
    r3["icon_custom_emoji_id"] = BAG
    rows.append([r3])
    back = {"text": BACK, "callback_data": "main", "style": "danger"}
    rows.append([back])
    m = []
    m.append("💳 <b>ОПЛАТА ЗАКАЗА</b>")
    m.append("")
    m.append("📦 Товар: <b>" + title + "</b>")
    m.append("👤 Получатель: <code>" + target + "</code>")
    amount = str(price) + "." + str(kop)
    m.append("💰 К оплате: <code>" + amount + "</code> <b>грн</b>")
    m.append("")
    m.append("⬇️ <i>Выбери способ оплаты ниже.</i>")
    m.append("<i>Оплата определяется автоматически.</i>")
    send(c, "\n".join(m), {"inline_keyboard": rows})


def check_pay(c, oid):
    o = ORD.get(oid)
    if not o:
        send(c, "❌ Заказ не найден.")
        return
    if o.get("done"):
        send(c, "✅ Заказ уже оплачен!", M_KB)
        return
    if settle(oid):
        return
    send(c, "⏳ Платёж ещё не поступил. Бот проверяет автоматически.")


def ask_target(c, title, price):
    ST[c] = {"title": title, "price": price}
    t1 = "📦 <b>" + title + "</b> — <code>" + str(price) + "</code> грн"
    t2 = "\n\n👤 Отправь @username получателя:"
    send(c, t1 + t2, B_KB)


def on_callback(cb):
    c = cb["message"]["chat"]["id"]
    d = cb.get("data", "")
    post("answerCallbackQuery", {"callback_query_id": cb["id"]})
    if d == "main":
        ST.pop(c, None)
        send(c, TXT, M_KB)
    elif d.startswith("chk:"):
        check_pay(c, d[4:])
    elif d.startswith("card:"):
        o = ORD.get(d[5:])
        if not o:
            return
        amount = "{:.2f}".format(o["kop"] / 100)
        if not MONO_CARD:
            send(c, "⚠️ Оплата картой временно недоступна. "
                 "Напиши админу: @" + ADM)
            log("MONO_CARD IS NOT SET")
            return
        t = "💳 Карта Mono: <code>" + MONO_CARD + "</code>\n"
        t += "Сумма строго: <code>" + amount + "</code> грн\n"
        t += "После оплаты бот подтвердит заказ сам."
        send(c, t)
    elif d.startswith("done:"):
        if cb["from"]["id"] != ADMIN_ID:
            return
        o = ORD.get(d[5:])
        if o:
            send(o["c"], "🎉 Заказ <b>" + o["t"] + "</b> выдан!")
            send(c, "Отмечено как выдано.")


PRICE_RE = r"(.+?)\s*[—–-]\s*(\d+)\s*грн"


def on_message(m):
    c = m["chat"]["id"]
    t = (m.get("text") or "").strip()
    if not t:
        return
    is_admin = m["from"]["id"] == ADMIN_ID
    if is_admin:
        ids = []
        for e in (m.get("entities") or []):
            if e.get("type") == "custom_emoji":
                ids.append(str(e.get("custom_emoji_id")))
        if ids:
            lines = ["ID эмодзи:"]
            for i in ids:
                lines.append("<code>" + i + "</code>")
            send(c, "\n".join(lines))
            return
    if t.startswith("/start") or "В главное меню" in t:
        ST.pop(c, None)
        send(c, TXT, M_KB)
        return
    if t.startswith("/admin") and is_admin:
        card = MONO_CARD if MONO_CARD else "НЕ ЗАДАНА"
        pend = 0
        for o in ORD.values():
            if not o.get("done"):
                pend += 1
        msg = "Заказов: " + str(len(ORD)) + "\n"
        msg += "Ожидают оплаты: " + str(pend) + "\n"
        msg += "Карта: " + card + "\n"
        msg += "Mono токен: " + ("задан" if MONO_PERS else "НЕ ЗАДАН") + "\n"
        msg += "CryptoBot: " + ("задан" if CPAY else "НЕ ЗАДАН")
        send(c, msg)
        return
    if t == "ТГ Звёзды":
        send(c, "⭐️ Выбери пакет:", S_KB)
        return
    if t == "Telegram Premium":
        send(c, "👑 Выбери срок:", P_KB)
        return
    if t == "Поддержка":
        send(c, "🆘 Пиши админу: @" + ADM)
        return
    mm = re.match(PRICE_RE, t, re.I)
    up = t.upper()
    if mm and ("STARS" in up or "МЕС" in up or "ГОД" in up):
        ask_target(c, mm.group(1).strip(), int(mm.group(2)))
        return
    st = ST.get(c)
    if st and "price" in st:
        order(c, st["title"], st["price"], t)
        ST.pop(c, None)
        return
    send(c, TXT, M_KB)


def handle(u):
    try:
        kind = "message"
        if u.get("callback_query"):
            kind = "callback"
        log("UPDATE", u.get("update_id"), kind)
        if u.get("callback_query"):
            on_callback(u["callback_query"])
        elif u.get("message"):
            on_message(u["message"])
    except Exception as e:
        log("HANDLE EXC", repr(e))


def loop():
    me = post("getMe", {})
    if me.get("ok"):
        log("BOT OK @" + str(me["result"].get("username")))
    else:
        log("BOT TOKEN PROBLEM:", me)
    wh = post("deleteWebhook", {"drop_pending_updates": True})
    log("deleteWebhook:", wh)
    off = 0
    while True:
        try:
            q = {"offset": off, "timeout": 10}
            r = post("getUpdates", q, timeout=25)
            if isinstance(r, dict) and r.get("ok"):
                for u in r.get("result", []):
                    off = u.get("update_id", 0) + 1
                    th = threading.Thread(target=handle, args=(u,))
                    th.daemon = True
                    th.start()
            else:
                time.sleep(3)
        except Exception as e:
            log("LOOP EXC", repr(e))
            time.sleep(2)


if __name__ == "__main__":
    log("PYTHON", sys.version.split()[0])
    log("STARTING, FANCY =", FANCY, "TOKEN SET =", bool(TOKEN),
        "MONO_CARD SET =", bool(MONO_CARD), "MONO_PERS SET =",
        bool(MONO_PERS), "CPAY SET =", bool(CPAY), "ADMIN_ID =", ADMIN_ID)
    threading.Thread(target=loop, daemon=False).start()
    pw = threading.Thread(target=pay_worker)
    pw.daemon = True
    pw.start()
    port = env_int("PORT", 8080)
    try:
        HTTPServer(("0.0.0.0", port), H).serve_forever()
    except Exception as e:
        log("HTTP SERVER FAIL", repr(e))
        while True:
            time.sleep(60)
