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

b1 = bt("ТГ Звёзды", P, "5447644880824181073")
b2 = bt("Telegram Premium", S, "5372981976804366741")
b3 = bt("Подарки", P, "5280615440928758599")
b4 = bt("Эксклюзивные мишки", S, "5393388014967735297")
b5 = bt("NFT-подарки", S, "5424972470023104089")
b6 = bt("Поддержка", D, "5193180261948339126")
M_KB = kb([[b1, b2], [b3, b4], [b5, b6]])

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
L.append("⭐️ <b>Stars</b> • 👑 <b>Premium</b> • 🎁 <b>Подарки</b>")
L.append("🧸 <b>Мишки</b> • 🖼 <b>NFT</b>")
L.append("🆘 Админ: @" + ADM)
L.append("⬇️ <i>Выбери раздел внизу</i> ⬇️")
TXT = "\n".join(L)


def add(d, name, col, price, ico=""):
    d[name] = (col, price, ico)


GIFTS = {}
add(GIFTS, "Сердце (15⭐)", "", 12, "5193180261948339126")
add(GIFTS, "Мишка (15⭐)", "", 12, "5280598054901145762")
add(GIFTS, "Роза (25⭐)", "", 20, "5940406697737589990")
add(GIFTS, "Коробка (25⭐)", "", 20, "5280615440928758599")
add(GIFTS, "🍾 Шампанское (50⭐)", "", 39)
add(GIFTS, "Торт (50⭐)", "", 39, "5280659198055572187")
add(GIFTS, "Кубок (100⭐)", "", 78, "5406620426954616904")
add(GIFTS, "Бриллиант (100⭐)", "", 78, "5411173242612249646")

EX_BEARS = {}
add(EX_BEARS, "Toy Bear", "toybear", 520, "5393388014967735297")
add(EX_BEARS, "Valentine Bear", "valentinebear", 240, "5850500039956239502")
add(EX_BEARS, "🎅 Santa Bear", "santabear", 270)
add(EX_BEARS, "🌷 Spring Bear", "springbear", 220)
add(EX_BEARS, "🎃 Spooky Bear", "spookybear", 290)
add(EX_BEARS, "🐰 Easter Bear", "easterbear", 245)

NFTS = {}
add(NFTS, "Plush Pepe", "plushpepe", 95000, "5454303841069588441")
add(NFTS, "Durov's Cap", "durovscap", 22000, "5166159334199002346")
add(NFTS, "Precious Peach", "preciouspeach", 9500, "5456584112221479756")
add(NFTS, "⌚️ Swiss Watch", "swisswatch", 1450)
add(NFTS, "Vintage Cigar", "vintagecigar", 980, "5456554077515178737")
add(NFTS, "Scared Cat", "scaredcat", 1250, "5165820761927058726")
add(NFTS, "Diamond Ring", "diamondring", 790, "5402100905883488232")
add(NFTS, "Crystal Ball", "crystalball", 540, "5271810272640643747")
add(NFTS, "Top Hat", "tophat", 420, "5323337128434755671")
add(NFTS, "Berry Box", "berrybox", 310, "5285492664056182813")
add(NFTS, "Evil Eye", "evileye", 260, "5453916903170924606")
add(NFTS, "Spiced Wine", "spicedwine", 230, "5429410184852171155")
add(NFTS, "Homemade Cake", "homemadecake", 190, "5280659198055572187")
add(NFTS, "🍬 Candy Cane", "candycane", 175)
add(NFTS, "Lol Pop", "lolpop", 160, "5262504019108066632")

CG1 = "https://api.coingecko.com/api/v3/simple/price"
CG2 = "?ids=the-open-network&vs_currencies=uah"
CG_URL = CG1 + CG2
FR1 = "https://fragment.com/gifts/"
FR2 = "?sort=price_asc&filter=sale"
UA = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
}
RE1 = re.compile(r'icon-ton[^>]*>\s*([0-9][0-9\s,\.]*)\s*<')
RE2 = re.compile(r'tm-value[^>]*>\s*([0-9][0-9\s,\.]*)\s*<')


def ton_uah():
    now = int(time.time())
    if now - PC.get("ts", 0) > 300:
        try:
            r = SESS.get(CG_URL, timeout=6).json()
            PC["rate"] = float(r["the-open-network"]["uah"])
            log("TON RATE", PC["rate"])
        except Exception as e:
            log("TON RATE FAIL", repr(e), "using", PC.get("rate", 52.0))
        PC["ts"] = now
    return PC.get("rate", 52.0)


def ton_values(html):
    found = RE1.findall(html) + RE2.findall(html)
    vals = []
    for raw_v in found:
        s = raw_v.replace(",", "").replace(" ", "").strip()
        try:
            v = float(s)
        except Exception:
            continue
        if 0.5 <= v <= 500000:
            vals.append(v)
    return vals


def parse_ton_price(html):
    vals = ton_values(html)
    if not vals:
        return 0
    return round(min(vals) * ton_uah()) + MARKUP


def frag_floor(col, fb):
    now = int(time.time())
    c = PC.get(col)
    if c and now - c[0] < 300:
        return c[1]
    try:
        resp = SESS.get(FR1 + col + FR2, headers=UA, timeout=6)
        pr = parse_ton_price(resp.text)
        if pr:
            log("PRICE OK", col, pr)
            PC[col] = (now, pr)
            return pr
        log("PRICE FAIL", col, "status", resp.status_code,
            "len", len(resp.text))
    except Exception as e:
        log("PRICE EXC", col, repr(e))
    PC[col] = (now, fb)
    return fb


def get_price(link):
    low = link.lower().strip()
    ok = "t.me/nft/" in low or "fragment.com" in low
    slug = low.rstrip("/").split("/")[-1]
    if not ok or "-" not in slug:
        return 0
    col = slug.split("-", 1)[0]
    urls = ["https://fragment.com/gift/" + slug, FR1 + col + FR2]
    for u in urls:
        try:
            pr = parse_ton_price(SESS.get(u, headers=UA, timeout=6).text)
            if pr:
                return pr
        except Exception:
            pass
    return 0


def cat(d, p, nft=False):
    rows = []
    for k, v in d.items():
        col, fb, ico = v
        price = frag_floor(col, fb) if nft else fb
        b = {"text": k + " — " + str(price) + " грн"}
        b["callback_data"] = p + ":" + k
        b["style"] = "success"
        if ico:
            b["icon_custom_emoji_id"] = ico
        rows.append([b])
    if nft:
        lb = {"text": "Прислать ссылку на свой NFT / Мишку"}
        lb["callback_data"] = "link_nft"
        lb["style"] = "primary"
        lb["icon_custom_emoji_id"] = "5244571401070865140"
        rows.append([lb])
    back = {"text": BACK, "callback_data": "main", "style": "danger"}
    rows.append([back])
    return {"inline_keyboard": rows}


def cpay(m, d):
    if not CPAY:
        return {}
    try:
        url = "https://pay.crypt.bot/api/" + m
        h = {"Crypto-Pay-API-Token": CPAY}
        return SESS.post(url, json=d, headers=h, timeout=12).json()
    except Exception:
        return {}


def mono_paid(kop, ts):
    if not MONO_PERS:
        return False
    now = int(time.time())
    if now - MC.get("ts", 0) >= 62:
        try:
            u = "https://api.monobank.ua/personal/statement/0/"
            u = u + str(now - 1800)
            h = {"X-Token": MONO_PERS}
            r = SESS.get(u, headers=h, timeout=10).json()
            if isinstance(r, list):
                MC["ts"] = now
                MC["tx"] = r
        except Exception:
            pass
    for x in MC.get("tx", []):
        if x.get("amount") == kop and x.get("time", 0) >= ts - 60:
            return True
    return False


def order(c, title, price, target):
    now = int(time.time())
    oid = str(c) + "_" + str(now)
    kop = random.randint(11, 89)
    req = {"asset": "USDT", "amount": str(round(price / 45.6, 2))}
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
    m.append("⬇️ <i>Выбери способ оплаты ниже:</i>")
    send(c, "\n".join(m), {"inline_keyboard": rows})


def check_pay(c, oid):
    o = ORD.get(oid)
    if not o:
        send(c, "❌ Заказ не найден.")
        return
    if o.get("done"):
        send(c, "✅ Заказ уже оплачен!", M_KB)
        return
    paid = False
    if o.get("id"):
        r = cpay("getInvoices", {"invoice_ids": str(o["id"])})
        if isinstance(r, dict) and r.get("ok"):
            items = r.get("result", {}).get("items", [])
            if items and items[0].get("status") == "paid":
                paid = True
    if not paid and not mono_paid(o.get("kop", 0), o.get("ts", 0)):
        send(c, "⏳ Платёж ещё не поступил.")
        return
    o["done"] = True
    t1 = "✅ <b>ОПЛАТА ПОДТВЕРЖДЕНА!</b>\n"
    t2 = "📦 <b>" + o["t"] + "</b> для <code>" + o["u"] + "</code> в работе."
    send(c, t1 + t2, M_KB)
    if ADMIN_ID:
        amount = "{:.2f}".format(o.get("kop", 0) / 100)
        n1 = "🔔 <b>НОВЫЙ ЗАКАЗ!</b>\n📦 <b>" + o["t"] + "</b> | "
        n2 = "<code>" + amount + "</code> грн | <code>" + o["u"] + "</code>"
        btn = {"text": "✅ ВЫДАНО", "callback_data": "done:" + oid}
        btn["style"] = "success"
        send(ADMIN_ID, n1 + n2, {"inline_keyboard": [[btn]]})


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
        if o:
            amount = "{:.2f}".format(o["kop"] / 100)
            t = "💳 Карта Mono: <code>" + MONO_CARD + "</code>\n"
            t += "Сумма строго: <code>" + amount + "</code> грн\n"
            t += "После оплаты нажми «Проверить оплату»."
            send(c, t)
    elif d.startswith("done:"):
        if cb["from"]["id"] != ADMIN_ID:
            return
        o = ORD.get(d[5:])
        if o:
            send(o["c"], "🎉 Заказ <b>" + o["t"] + "</b> выдан!")
            send(c, "Отмечено как выдано.")
    elif d == "link_nft":
        ST[c] = {"mode": "link"}
        t = "Пришли ссылку на NFT (t.me/nft/... или fragment.com/gift/...):"
        send(c, t, B_KB)
    else:
        p, _, k = d.partition(":")
        src = {"gift": GIFTS, "bear": EX_BEARS, "nft": NFTS}.get(p)
        if src and k in src:
            col, fb, ico = src[k]
            price = frag_floor(col, fb) if p == "nft" else fb
            ask_target(c, k, price)


PRICE_RE = r"(.+?)\s*[—–-]\s*(\d+)\s*грн"


def on_message(m):
    c = m["chat"]["id"]
    t = (m.get("text") or "").strip()
    if not t:
        return
    if t.startswith("/start") or "В главное меню" in t:
        ST.pop(c, None)
        send(c, TXT, M_KB)
        return
    if t.startswith("/admin") and m["from"]["id"] == ADMIN_ID:
        send(c, "Заказов: " + str(len(ORD)))
        return
    if t == "ТГ Звёзды":
        send(c, "⭐️ Выбери пакет:", S_KB)
        return
    if t == "Telegram Premium":
        send(c, "👑 Выбери срок:", P_KB)
        return
    if t == "Подарки":
        send(c, "🎁 Выбери подарок:", cat(GIFTS, "gift"))
        return
    if t == "Эксклюзивные мишки":
        send(c, "🧸 Выбери мишку:", cat(EX_BEARS, "bear", True))
        return
    if t == "NFT-подарки":
        send(c, "🖼 Выбери NFT:", cat(NFTS, "nft", True))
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
    if st and st.get("mode") == "link":
        pr = get_price(t)
        if pr:
            ask_target(c, "NFT " + t, pr)
        else:
            send(c, "❌ Не удалось определить цену. Проверь ссылку.")
        return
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
    log("STARTING, FANCY =", FANCY, "MARKUP =", MARKUP,
        "TOKEN SET =", bool(TOKEN))
    threading.Thread(target=loop, daemon=False).start()
    port = int(os.environ.get("PORT", 8080))
    HTTPServer(("0.0.0.0", port), H).serve_forever()
