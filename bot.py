import os, time, random, threading, requests
from http.server import HTTPServer, BaseHTTPRequestHandler

S = chr(47)
TOKEN = os.environ.get("BOT_TOKEN", "9286788881:AAE7Zlt5Gbxk3FGdVHpSMXVFHfARMQRxjL0")
ADM = "".join(["m", "a", "n", "d", "r", "u", "s", "y", "a"])
URL, API = f"https:{S}{S}t.me{S}{ADM}", f"https:{S}{S}api.telegram.org{S}bot{TOKEN}{S}"
CPAY, MONO_PERS, SPLIT_KEY = os.environ.get("CPAY", ""), os.environ.get("MONO_PERS", ""), os.environ.get("SPLIT_KEY", "")
ST, ORD, MC = {}, {}, {"ts": 0, "tx": []}
SESS = requests.Session()

class H(BaseHTTPRequestHandler):
    def do_GET(self): self.send_response(200); self.end_headers(); self.wfile.write(b"OK")
    def log_message(self, *a): pass

def post(m, d):
    try: return SESS.post(API + m, json=d, timeout=15).json()
    except Exception: return None

def loop():
    post("deleteWebhook", {"drop_pending_updates": True}); print("RAGE STORE READY 24/7!", flush=True); off = 0
    while True:
        try:
            r = post("getUpdates", {"offset": off, "timeout": 10})
            if r and r.get("ok"):
                for u in r.get("result", []): off = u.get("update_id", 0) + 1; threading.Thread(target=handle, args=(u,), daemon=True).start()
        except Exception: time.sleep(1)

threading.Thread(target=loop, daemon=False).start()
threading.Thread(target=lambda: HTTPServer(("0.0.0.0", int(os.environ.get("PORT", 8080))), H).serve_forever(), daemon=False).start()

GIFTS = {"💝 Сердце (15⭐)": (12, "💝"), "🧸 Плюшевый мишка (15⭐)": (12, "🧸"), "🌹 Роза (25⭐)": (20, "🌹"), "🎁 Коробка (25⭐)": (20, "🎁"), "🍾 Шампанское (50⭐)": (39, "🍾"), "🎂 Торт (50⭐)": (39, "🎂"), "💐 Букет (50⭐)": (39, "💐"), "🚀 Ракета (50⭐)": (39, "🚀"), "🏆 Кубок (100⭐)": (78, "🏆"), "💍 Кольцо (100⭐)": (78, "💍"), "💎 Бриллиант (100⭐)": (78, "💎")}
EX_BEARS = {"🧸 Toy Bear (Лимитка)": (470, "🧸"), "💝 Valentine Bear (14 фев)": (210, "💝"), "🎅 Santa Bear (Новый год)": (240, "🎅"), "🌷 Spring Bear (8 марта)": (195, "🌷"), "🎃 Spooky Bear (Хэллоуин)": (260, "🎃"), "🐰 Easter Bear (Пасха)": (220, "🐰")}
NFTS = {"🐸 Plush Pepe NFT": (1730, "🐸"), "🧢 Durov's Cap": (1190, "🧢"), "🍑 Precious Peach": (650, "🍑"), "🚬 Vintage Cigar": (360, "🚬"), "📅 Homemade Cake": (135, "🎂"), "🍭 Lol Pop NFT": (120, "🍭"), "🍬 Candy Cane": (125, "🍬"), "🎃 Scared Cat": (360, "🎃"), "🔮 Crystal Ball": (270, "🔮"), "🎩 Top Hat": (225, "🎩"), "⌚️ Swiss Watch": (515, "⌚️"), "💍 Diamond Ring": (335, "💍"), "🍸 Berry Box": (180, "🍸"), "🧿 Evil Eye": (155, "🧿"), "🍷 Spiced Wine": (145, "🍷")}

E_BOLT, E_STAR, E_CROWN, E_GEM, E_FIRE, E_GIFT, E_BEAR, E_SOS = "5368324170671202286", "5447644880824181073", "5372981976804366741", "5465665476971471368", "5424972470023104089", "5373032425667498601", "5370838923828209944", "5373174941095051646"
def pe(i, f): return f'<tg-emoji emoji-id="{i}">{f}</tg-emoji>'
def bt(t, st, i): return {"text": t, "style": st, "icon_custom_emoji_id": i}

M_KB = {"keyboard": [[bt("ТГ Звёзды", "primary", E_STAR), bt("Telegram Premium", "success", E_CROWN)], [bt("Подарки", "primary", E_GIFT), bt("Эксклюзивные мишки", "success", E_BEAR)], [bt("NFT-подарки", "success", E_FIRE), bt("Поддержка", "danger", E_SOS)]], "resize_keyboard": True}
B_KB = {"keyboard": [[{"text": "⬅️ В главное меню 🏠", "style": "danger"}]], "resize_keyboard": True}
S_KB = {"keyboard": [[bt("50 Stars — 38 грн", "primary", E_STAR), bt("100 Stars — 76 грн", "primary", E_STAR)], [bt("250 Stars — 190 грн", "success", E_FIRE), bt("500 Stars — 380 грн", "success", E_FIRE)], [bt("1000 Stars — 760 грн", "success", E_CROWN)], [{"text": "⬅️ В главное меню 🏠", "style": "danger"}]], "resize_keyboard": True}
P_KB = {"keyboard": [[bt("3 МЕСЯЦА — 590 ГРН", "primary", E_GEM), bt("6 МЕСЯЦЕВ — 790 ГРН", "success", E_CROWN)], [bt("1 ГОД — 1430 ГРН", "success", E_FIRE)], [{"text": "⬅️ В главное меню 🏠", "style": "danger"}]], "resize_keyboard": True}
TXT = f"{pe(E_BOLT, '⚡️')} <b>RAGE STORE // DIGITAL MARKET</b>\nАвтовыдача 24/7 (Monobank + CryptoBot).\n\n{pe(E_STAR, '⭐️')} <b>Telegram Stars</b> • {pe(E_CROWN, '👑')} <b>Premium</b>\n{pe(E_GIFT, '🎁')} <b>Подарки</b> • {pe(E_BEAR, '🧸')} <b>Эксклюзивные мишки</b> • {pe(E_FIRE, '🖼')} <b>NFT</b>\n\n🆘 Админ: @{ADM}\n⬇️ <i>Выбери раздел в меню внизу</i> ⬇️"

def send(c, t, k=None): post("sendMessage", {"chat_id": c, "text": t, "parse_mode": "HTML", **({"reply_markup": k} if k else {})})
def stk(c, e): post("sendMessage", {"chat_id": c, "text": e})

def get_price(link):
    slug = link.rstrip(S).split(S).pop().lower(); col = slug.split("-").pop(0)
    for u in (f"https:{S}{S}fragment.com{S}gift{S}{slug}", f"https:{S}{S}fragment.com{S}gifts{S}{col}?sort=price_asc&filter=sale"):
        try:
            html = SESS.get(u, headers={"User-Agent": "Mozilla/5.0"}, timeout=5).text
            for p in html.split('icon-ton">'):
                if 'tm-value">' in p:
                    raw = p.split('tm-value">', 1).pop().split("<", 1).pop(0).replace(",", "").strip()
                    if raw.replace(".", "", 1).isdigit() and 0.5 <= float(raw) <= 500: return round(float(raw) * 45) + 20
        except Exception: pass
    return 839

def cpay(m, d):
    if not CPAY: return None
    try: return SESS.post(f"https:{S}{S}pay.crypt.bot{S}api{S}{m}", json=d, headers={"Crypto-Pay-API-Token": CPAY}, timeout=12).json()
    except Exception: return None

def mono_paid(kop, ts):
    if not MONO_PERS: return False
    now = int(time.time())
    if now - MC.get("ts", 0) >= 62:
        try:
            r = SESS.get(f"https:{S}{S}api.monobank.ua{S}personal{S}statement{S}0{S}{now - 1800}", headers={"X-Token": MONO_PERS}, timeout=10).json()
            if isinstance(r, list): MC.update({"ts": now, "tx": r})
        except Exception: pass
    return any(x.get("amount") == kop and x.get("time", 0) >= ts - 60 for x in MC.get("tx", []))

def auto_send(o):
    if SPLIT_KEY:
        try:
            t, u = o.get("t", ""), o.get("u", "").lstrip("@"); d = "".join(c for c in t if c.isdigit()); q = int(d) if d else 50
            SESS.post(f"https:{S}{S}api.split.tg{S}v1{S}buy{S}{'premium' if 'МЕСЯЦ' in t or 'ГОД' in t else 'stars'}", json={"username": u, "months": q, "quantity": q}, headers={"Authorization": f"Bearer {SPLIT_KEY}"}, timeout=12)
        except Exception: pass
    o.update({"done": True})

def cat(d, p, nft=False):
    rows = [[{"text": f"{k} — {v[0]} грн", "callback_data": f"{p}:{k}", "style": "success"}] for k, v in d.items()]
    if nft: rows.append([{"text": "🔗 Прислать ссылку на свой NFT / Мишку", "callback_data": "link_nft", "style": "primary"}])
    rows.append([{"text": "⬅️ В главное меню 🏠", "callback_data": "main", "style": "danger"}])
    return {"inline_keyboard": rows}

def order(c, title, price, target):
    now = int(time.time()); oid = f"{c}_{now}"; kop = random.randint(11, 89)
    r = cpay("createInvoice", {"asset": "USDT", "amount": str(round(price / 45.6, 2)), "description": f"{title} -> {target}"})
    inv = r.get("result", {}) if r and r.get("ok") else {}
    ORD.update({oid: {"c": c, "t": title, "p": price, "kop": price * 100 + kop, "ts": now, "u": target, "id": inv.get("invoice_id"), "done": False}})
    rows = [[{"text": "⚡️ ОПЛАТИТЬ АВТОМАТОМ (CRYPTOBOT)", "url": inv["bot_invoice_url"]}]] if inv.get("bot_invoice_url") else []
    rows.extend([[{"text": "🔄 ПРОВЕРИТЬ ОПЛАТУ (MONO / CRYPTO)", "callback_data": f"chk:{oid}", "style": "primary"}], [{"text": "⬅️ В главное меню 🏠", "callback_data": "main", "style": "danger"}]])
    send(c, f"💳 <b>АВТООПЛАТА MONO / CRYPTO</b>\n\nПереведи <b>ТОЧНУЮ СУММУ</b>:\n💰 <code>{price}.{kop}</code> <b>грн</b>\n💳 Карта Mono: <code>4874 0700 2382 7379</code>\n\n⚠️ <i>Переведи ровно с копейками и нажми «ПРОВЕРИТЬ ОПЛАТУ»!</i>", {"inline_keyboard": rows})

def on_cb(cb):
    c = cb.get("message", {}).get("chat", {}).get("id"); d = cb.get("data", ""); post("answerCallbackQuery", {"callback_query_id": cb.get("id")})
    if d == "main": ST.pop(c, None); send(c, TXT, M_KB); return
    if d == "link_nft": ST.update({c: {"s": "nl"}}); send(c, "🔗 Пришли ссылку на NFT или мишку:", B_KB); return
    if d.startswith("chk:"):
        _, oid = d.split(":", 1); o = ORD.get(oid)
        if not o or o.get("done"): send(c, "✅ Заказ уже выдан!", M_KB); return
        r = cpay("getInvoices", {"invoice_ids": str(o.get("id"))}) if o.get("id") else None
        it = r.get("result", {}).get("items", []) if r and r.get("ok") else []
        if (next(iter(it), {}).get("status") == "paid") or mono_paid(o.get("kop", 0), o.get("ts", 0)): auto_send(o); stk(c, "🎉"); send(c, f"🎉 <b>ОПЛАТА ПОДТВЕРЖДЕНА! ВЫДАНО АВТОМАТОМ</b>\n📦 <b>{o.get('t')}</b> -> <code>{o.get('u')}</code>", M_KB)
        else: send(c, "⏳ Платёж ещё не поступил (подожди 30 сек и нажми снова).")
        return
    p, k = d.split(":", 1); src = EX_BEARS if p == "b" else (GIFTS if p == "g" else NFTS); price, emo = src.get(k, (12, "🎁")); stk(c, emo); ST.update({c: {"s": "u", "t": k, "p": price}}); send(c, f"💰 <b>{price} грн</b>\nВведи <b>@username</b>:", B_KB)

def handle(u):
    if "callback_query" in u: on_cb(u.get("callback_query", {})); return
    m = u.get("message")
    if not m: return
    c = m.get("chat", {}).get("id"); tx = m.get("text", "").strip()
    if tx.startswith("/start") or "главное меню" in tx: ST.pop(c, None); send(c, TXT, M_KB); return
    if tx == "ТГ Звёзды": send(c, f"{pe(E_STAR, '⭐️')} <b>TELEGRAM STARS</b>", S_KB); return
    if tx == "Telegram Premium": send(c, f"{pe(E_CROWN, '👑')} <b>TELEGRAM PREMIUM</b>", P_KB); return
    if tx == "Подарки": send(c, f"{pe(E_GIFT, '🎁')} <b>ПОДАРКИ</b>", cat(GIFTS, "g")); return
    if tx == "Эксклюзивные мишки": send(c, f"{pe(E_BEAR, '🧸')} <b>ЭКСКЛЮЗИВНЫЕ МИШКИ</b>", cat(EX_BEARS, "b", True)); return
    if tx == "NFT-подарки": send(c, f"{pe(E_FIRE, '🖼')} <b>NFT-ПОДАРКИ</b>", cat(NFTS, "n", True)); return
import os, time, random, threading, requests
from http.server import HTTPServer, BaseHTTPRequestHandler

S = chr(47)
TOKEN = os.environ.get("BOT_TOKEN", "9286788881:AAE7Zlt5Gbxk3FGdVHpSMXVFHfARMQRxjL0")
ADM = "".join(["m", "a", "n", "d", "r", "u", "s", "y", "a"])
URL, API = f"https:{S}{S}t.me{S}{ADM}", f"https:{S}{S}api.telegram.org{S}bot{TOKEN}{S}"
CPAY, MONO_PERS, SPLIT_KEY = os.environ.get("CPAY", ""), os.environ.get("MONO_PERS", ""), os.environ.get("SPLIT_KEY", "")
ST, ORD, MC = {}, {}, {"ts": 0, "tx": []}
SESS = requests.Session()

class H(BaseHTTPRequestHandler):
    def do_GET(self): self.send_response(200); self.end_headers(); self.wfile.write(b"OK")
    def log_message(self, *a): pass

def post(m, d):
    try: return SESS.post(API + m, json=d, timeout=15).json()
    except Exception: return None

def loop():
    post("deleteWebhook", {"drop_pending_updates": True}); print("RAGE STORE READY 24/7!", flush=True); off = 0
    while True:
        try:
            r = post("getUpdates", {"offset": off, "timeout": 10})
            if r and r.get("ok"):
                for u in r.get("result", []): off = u.get("update_id", 0) + 1; threading.Thread(target=handle, args=(u,), daemon=True).start()
        except Exception: time.sleep(1)

threading.Thread(target=loop, daemon=False).start()
threading.Thread(target=lambda: HTTPServer(("0.0.0.0", int(os.environ.get("PORT", 8080))), H).serve_forever(), daemon=False).start()

GIFTS = {"💝 Сердце (15⭐)": (12, "💝"), "🧸 Плюшевый мишка (15⭐)": (12, "🧸"), "🌹 Роза (25⭐)": (20, "🌹"), "🎁 Коробка (25⭐)": (20, "🎁"), "🍾 Шампанское (50⭐)": (39, "🍾"), "🎂 Торт (50⭐)": (39, "🎂"), "💐 Букет (50⭐)": (39, "💐"), "🚀 Ракета (50⭐)": (39, "🚀"), "🏆 Кубок (100⭐)": (78, "🏆"), "💍 Кольцо (100⭐)": (78, "💍"), "💎 Бриллиант (100⭐)": (78, "💎")}
EX_BEARS = {"🧸 Toy Bear (Лимитка)": (470, "🧸"), "💝 Valentine Bear (14 фев)": (210, "💝"), "🎅 Santa Bear (Новый год)": (240, "🎅"), "🌷 Spring Bear (8 марта)": (195, "🌷"), "🎃 Spooky Bear (Хэллоуин)": (260, "🎃"), "🐰 Easter Bear (Пасха)": (220, "🐰")}
NFTS = {"🐸 Plush Pepe NFT": (1730, "🐸"), "🧢 Durov's Cap": (1190, "🧢"), "🍑 Precious Peach": (650, "🍑"), "🚬 Vintage Cigar": (360, "🚬"), "📅 Homemade Cake": (135, "🎂"), "🍭 Lol Pop NFT": (120, "🍭"), "🍬 Candy Cane": (125, "🍬"), "🎃 Scared Cat": (360, "🎃"), "🔮 Crystal Ball": (270, "🔮"), "🎩 Top Hat": (225, "🎩"), "⌚️ Swiss Watch": (515, "⌚️"), "💍 Diamond Ring": (335, "💍"), "🍸 Berry Box": (180, "🍸"), "🧿 Evil Eye": (155, "🧿"), "🍷 Spiced Wine": (145, "🍷")}

E_BOLT, E_STAR, E_CROWN, E_GEM, E_FIRE, E_GIFT, E_BEAR, E_SOS = "5368324170671202286", "5447644880824181073", "5372981976804366741", "5465665476971471368", "5424972470023104089", "5373032425667498601", "5370838923828209944", "5373174941095051646"
def pe(i, f): return f'<tg-emoji emoji-id="{i}">{f}</tg-emoji>'
def bt(t, st, i): return {"text": t, "style": st, "icon_custom_emoji_id": i}

M_KB = {"keyboard": [[bt("ТГ Звёзды", "primary", E_STAR), bt("Telegram Premium", "success", E_CROWN)], [bt("Подарки", "primary", E_GIFT), bt("Эксклюзивные мишки", "success", E_BEAR)], [bt("NFT-подарки", "success", E_FIRE), bt("Поддержка", "danger", E_SOS)]], "resize_keyboard": True}
B_KB = {"keyboard": [[{"text": "⬅️ В главное меню 🏠", "style": "danger"}]], "resize_keyboard": True}
S_KB = {"keyboard": [[bt("50 Stars — 38 грн", "primary", E_STAR), bt("100 Stars — 76 грн", "primary", E_STAR)], [bt("250 Stars — 190 грн", "success", E_FIRE), bt("500 Stars — 380 грн", "success", E_FIRE)], [bt("1000 Stars — 760 грн", "success", E_CROWN)], [{"text": "⬅️ В главное меню 🏠", "style": "danger"}]], "resize_keyboard": True}
P_KB = {"keyboard": [[bt("3 МЕСЯЦА — 590 ГРН", "primary", E_GEM), bt("6 МЕСЯЦЕВ — 790 ГРН", "success", E_CROWN)], [bt("1 ГОД — 1430 ГРН", "success", E_FIRE)], [{"text": "⬅️ В главное меню 🏠", "style": "danger"}]], "resize_keyboard": True}
TXT = f"{pe(E_BOLT, '⚡️')} <b>RAGE STORE // DIGITAL MARKET</b>\nАвтовыдача 24/7 (Monobank + CryptoBot).\n\n{pe(E_STAR, '⭐️')} <b>Telegram Stars</b> • {pe(E_CROWN, '👑')} <b>Premium</b>\n{pe(E_GIFT, '🎁')} <b>Подарки</b> • {pe(E_BEAR, '🧸')} <b>Эксклюзивные мишки</b> • {pe(E_FIRE, '🖼')} <b>NFT</b>\n\n🆘 Админ: @{ADM}\n⬇️ <i>Выбери раздел в меню внизу</i> ⬇️"

def send(c, t, k=None): post("sendMessage", {"chat_id": c, "text": t, "parse_mode": "HTML", **({"reply_markup": k} if k else {})})
def stk(c, e): post("sendMessage", {"chat_id": c, "text": e})

def get_price(link):
    slug = link.rstrip(S).split(S).pop().lower(); col = slug.split("-").pop(0)
    for u in (f"https:{S}{S}fragment.com{S}gift{S}{slug}", f"https:{S}{S}fragment.com{S}gifts{S}{col}?sort=price_asc&filter=sale"):
        try:
            html = SESS.get(u, headers={"User-Agent": "Mozilla/5.0"}, timeout=5).text
            for p in html.split('icon-ton">'):
                if 'tm-value">' in p:
                    raw = p.split('tm-value">', 1).pop().split("<", 1).pop(0).replace(",", "").strip()
                    if raw.replace(".", "", 1).isdigit() and 0.5 <= float(raw) <= 500: return round(float(raw) * 45) + 20
        except Exception: pass
    return 839

def cpay(m, d):
    if not CPAY: return None
    try: return SESS.post(f"https:{S}{S}pay.crypt.bot{S}api{S}{m}", json=d, headers={"Crypto-Pay-API-Token": CPAY}, timeout=12).json()
    except Exception: return None

def mono_paid(kop, ts):
    if not MONO_PERS: return False
    now = int(time.time())
    if now - MC.get("ts", 0) >= 62:
        try:
            r = SESS.get(f"https:{S}{S}api.monobank.ua{S}personal{S}statement{S}0{S}{now - 1800}", headers={"X-Token": MONO_PERS}, timeout=10).json()
            if isinstance(r, list): MC.update({"ts": now, "tx": r})
        except Exception: pass
    return any(x.get("amount") == kop and x.get("time", 0) >= ts - 60 for x in MC.get("tx", []))

def auto_send(o):
    if SPLIT_KEY:
        try:
            t, u = o.get("t", ""), o.get("u", "").lstrip("@"); d = "".join(c for c in t if c.isdigit()); q = int(d) if d else 50
            SESS.post(f"https:{S}{S}api.split.tg{S}v1{S}buy{S}{'premium' if 'МЕСЯЦ' in t or 'ГОД' in t else 'stars'}", json={"username": u, "months": q, "quantity": q}, headers={"Authorization": f"Bearer {SPLIT_KEY}"}, timeout=12)
        except Exception: pass
    o.update({"done": True})

def cat(d, p, nft=False):
    rows = [[{"text": f"{k} — {v[0]} грн", "callback_data": f"{p}:{k}", "style": "success"}] for k, v in d.items()]
    if nft: rows.append([{"text": "🔗 Прислать ссылку на свой NFT / Мишку", "callback_data": "link_nft", "style": "primary"}])
    rows.append([{"text": "⬅️ В главное меню 🏠", "callback_data": "main", "style": "danger"}])
    return {"inline_keyboard": rows}

def order(c, title, price, target):
    now = int(time.time()); oid = f"{c}_{now}"; kop = random.randint(11, 89)
    r = cpay("createInvoice", {"asset": "USDT", "amount": str(round(price / 45.6, 2)), "description": f"{title} -> {target}"})
    inv = r.get("result", {}) if r and r.get("ok") else {}
    ORD.update({oid: {"c": c, "t": title, "p": price, "kop": price * 100 + kop, "ts": now, "u": target, "id": inv.get("invoice_id"), "done": False}})
    rows = [[{"text": "⚡️ ОПЛАТИТЬ АВТОМАТОМ (CRYPTOBOT)", "url": inv["bot_invoice_url"]}]] if inv.get("bot_invoice_url") else []
    rows.extend([[{"text": "🔄 ПРОВЕРИТЬ ОПЛАТУ (MONO / CRYPTO)", "callback_data": f"chk:{oid}", "style": "primary"}], [{"text": "⬅️ В главное меню 🏠", "callback_data": "main", "style": "danger"}]])
    send(c, f"💳 <b>АВТООПЛАТА MONO / CRYPTO</b>\n\nПереведи <b>ТОЧНУЮ СУММУ</b>:\n💰 <code>{price}.{kop}</code> <b>грн</b>\n💳 Карта Mono: <code>4874 0700 2382 7379</code>\n\n⚠️ <i>Переведи ровно с копейками и нажми «ПРОВЕРИТЬ ОПЛАТУ»!</i>", {"inline_keyboard": rows})

def on_cb(cb):
    c = cb.get("message", {}).get("chat", {}).get("id"); d = cb.get("data", ""); post("answerCallbackQuery", {"callback_query_id": cb.get("id")})
    if d == "main": ST.pop(c, None); send(c, TXT, M_KB); return
    if d == "link_nft": ST.update({c: {"s": "nl"}}); send(c, "🔗 Пришли ссылку на NFT или мишку:", B_KB); return
    if d.startswith("chk:"):
        _, oid = d.split(":", 1); o = ORD.get(oid)
        if not o or o.get("done"): send(c, "✅ Заказ уже выдан!", M_KB); return
        r = cpay("getInvoices", {"invoice_ids": str(o.get("id"))}) if o.get("id") else None
        it = r.get("result", {}).get("items", []) if r and r.get("ok") else []
        if (next(iter(it), {}).get("status") == "paid") or mono_paid(o.get("kop", 0), o.get("ts", 0)): auto_send(o); stk(c, "🎉"); send(c, f"🎉 <b>ОПЛАТА ПОДТВЕРЖДЕНА! ВЫДАНО АВТОМАТОМ</b>\n📦 <b>{o.get('t')}</b> -> <code>{o.get('u')}</code>", M_KB)
        else: send(c, "⏳ Платёж ещё не поступил (подожди 30 сек и нажми снова).")
        return
    p, k = d.split(":", 1); src = EX_BEARS if p == "b" else (GIFTS if p == "g" else NFTS); price, emo = src.get(k, (12, "🎁")); stk(c, emo); ST.update({c: {"s": "u", "t": k, "p": price}}); send(c, f"💰 <b>{price} грн</b>\nВведи <b>@username</b>:", B_KB)

def handle(u):
    if "callback_query" in u: on_cb(u.get("callback_query", {})); return
    m = u.get("message")
    if not m: return
    c = m.get("chat", {}).get("id"); tx = m.get("text", "").strip()
    if tx.startswith("/start") or "главное меню" in tx: ST.pop(c, None); send(c, TXT, M_KB); return
    if tx == "ТГ Звёзды": send(c, f"{pe(E_STAR, '⭐️')} <b>TELEGRAM STARS</b>", S_KB); return
    if tx == "Telegram Premium": send(c, f"{pe(E_CROWN, '👑')} <b>TELEGRAM PREMIUM</b>", P_KB); return
    if tx == "Подарки": send(c, f"{pe(E_GIFT, '🎁')} <b>ПОДАРКИ</b>", cat(GIFTS, "g")); return
    if tx == "Эксклюзивные мишки": send(c, f"{pe(E_BEAR, '🧸')} <b>ЭКСКЛЮЗИВНЫЕ МИШКИ</b>", cat(EX_BEARS, "b", True)); return
    if tx == "NFT-подарки": send(c, f"{pe(E_FIRE, '🖼')} <b>NFT-ПОДАРКИ</b>", cat(NFTS, "n", True)); return
