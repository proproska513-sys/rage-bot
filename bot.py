import os, time, random, threading, requests
from http.server import HTTPServer, BaseHTTPRequestHandler

S, TOKEN, ADM = chr(47), os.environ.get("BOT_TOKEN", ""), "mandrusya"
URL, API = f"https:{S}{S}t.me{S}{ADM}", f"https:{S}{S}api.telegram.org{S}bot{TOKEN}{S}"
CPAY, MONO_PERS = os.environ.get("CPAY", ""), os.environ.get("MONO_PERS", "")
ST, ORD, MC, CFG = {}, {}, {"ts": 0, "tx": []}, {"adm": 0}
SESS = requests.Session()

class H(BaseHTTPRequestHandler):
    def do_GET(self): self.send_response(200); self.end_headers(); self.wfile.write(b"OK")
    def log_message(self, *a): pass

def post(m, d):
    try: return SESS.post(API + m, json=d, timeout=15).json()
    except Exception: return {}

def loop():
    post("deleteWebhook", {"drop_pending_updates": True}); off = 0
    while True:
        try:
            r = post("getUpdates", {"offset": off, "timeout": 10})
            if isinstance(r, dict) and r.get("ok"):
                for u in r.get("result", []): off = u.get("update_id", 0) + 1; threading.Thread(target=handle, args=(u,), daemon=True).start()
        except Exception: time.sleep(1)

threading.Thread(target=loop, daemon=False).start()
threading.Thread(target=lambda: HTTPServer(("0.0.0.0", int(os.environ.get("PORT", 8080))), H).serve_forever(), daemon=False).start()

def send(c, t, k=None): post("sendMessage", {"chat_id": c, "text": t, "parse_mode": "HTML", **({"reply_markup": k} if k else {})})
def bt(t, st, i): return {"text": t, "style": st, "icon_custom_emoji_id": i}

M_KB = {"keyboard": [[bt("ТГ Звёзды", "primary", "5447644880824181073"), bt("Telegram Premium", "success", "5372981976804366741")], [bt("Подарки", "primary", "5373032425667498601"), bt("Эксклюзивные мишки", "success", "5370838923828209944")], [bt("NFT-подарки", "success", "5424972470023104089"), bt("Поддержка", "danger", "5373174941095051646")]], "resize_keyboard": True}
B_KB = {"keyboard": [[{"text": "⬅️ В главное меню 🏠", "style": "danger"}]], "resize_keyboard": True}
S_KB = {"keyboard": [[bt("50 Stars — 38 грн", "primary", "5447644880824181073"), bt("100 Stars — 76 грн", "primary", "5447644880824181073")], [bt("250 Stars — 190 грн", "success", "5424972470023104089"), bt("500 Stars — 380 грн", "success", "5424972470023104089")], [bt("1000 Stars — 760 грн", "success", "5372981976804366741")], [{"text": "⬅️ В главное меню 🏠", "style": "danger"}]], "resize_keyboard": True}
P_KB = {"keyboard": [[bt("3 МЕСЯЦА — 590 ГРН", "primary", "5465665476971471368"), bt("6 МЕСЯЦЕВ — 790 ГРН", "success", "5372981976804366741")], [bt("1 ГОД — 1430 ГРН", "success", "5424972470023104089")], [{"text": "⬅️ В главное меню 🏠", "style": "danger"}]], "resize_keyboard": True}
TXT = f'<tg-emoji emoji-id="5368324170671202286">⚡️</tg-emoji> <b>RAGE STORE // DIGITAL MARKET</b>\nОплата 24/7 (Monobank + CryptoBot).\n\n⭐️ <b>Stars</b> • 👑 <b>Premium</b> • 🎁 <b>Подарки</b> • 🧸 <b>Мишки</b> • 🖼 <b>NFT</b>\n🆘 Админ: @{ADM}\n⬇️ <i>Выбери раздел внизу</i> ⬇️'

GIFTS = {"Сердце (15⭐)": (12, "💝", "5373032425667498601"), "Мишка (15⭐)": (12, "🧸", "5370838923828209944"), "Роза (25⭐)": (20, "🌹", "5373032425667498601"), "Коробка (25⭐)": (20, "🎁", "5373032425667498601"), "Шампанское (50⭐)": (39, "🍾", "5424972470023104089"), "Торт (50⭐)": (39, "🎂", "5424972470023104089"), "Кубок (100⭐)": (78, "🏆", "5372981976804366741"), "Бриллиант (100⭐)": (78, "💎", "5465665476971471368")}
EX_BEARS = {"Toy Bear": (470, "🧸", "5370838923828209944"), "Valentine Bear": (210, "💝", "5370838923828209944"), "Santa Bear": (240, "🎅", "5370838923828209944"), "Spring Bear": (195, "🌷", "5370838923828209944"), "Spooky Bear": (260, "🎃", "5370838923828209944"), "Easter Bear": (220, "🐰", "5370838923828209944")}
NFTS = {"Plush Pepe": (1730, "🐸", "5424972470023104089"), "Durov's Cap": (1190, "🧢", "5372981976804366741"), "Precious Peach": (650, "🍑", "5424972470023104089"), "Vintage Cigar": (360, "🚬", "5424972470023104089"), "Homemade Cake": (135, "🎂", "5373032425667498601"), "Lol Pop": (120, "🍭", "5373032425667498601"), "Scared Cat": (360, "🎃", "5424972470023104089"), "Crystal Ball": (270, "🔮", "5465665476971471368"), "Swiss Watch": (515, "⌚️", "5372981976804366741"), "Diamond Ring": (335, "💍", "5465665476971471368")}

def cpay(m, d):
    try: return SESS.post(f"https:{S}{S}pay.crypt.bot{S}api{S}{m}", json=d, headers={"Crypto-Pay-API-Token": CPAY}, timeout=12).json() if CPAY else {}
    except Exception: return {}

def mono_paid(kop, ts):
    if not MONO_PERS: return False
    now = int(time.time())
    if now - MC.get("ts", 0) >= 62:
        try:
            r = SESS.get(f"https:{S}{S}api.monobank.ua{S}personal{S}statement{S}0{S}{now - 1800}", headers={"X-Token": MONO_PERS}, timeout=10).json()
            if isinstance(r, list): MC.update({"ts": now, "tx": r})
        except Exception: pass
    return any(x.get("amount") == kop and x.get("time", 0) >= ts - 60 for x in MC.get("tx", []))

def get_price(link):
    low = link.lower().strip()
    if ("t.me/nft/" not in low and "://fragment.com" not in low) or "-" not in low.rstrip(S).split(S).pop(): return 0
    slug = low.rstrip(S).split(S).pop(); col = slug.split("-", 1).pop(0)
    for u in (f"https:{S}{S}fragment.com{S}gift{S}{slug}", f"https:{S}{S}fragment.com{S}gifts{S}{col}?sort=price_asc&filter=sale"):
        try:
            html = SESS.get(u, headers={"User-Agent": "Mozilla/5.0"}, timeout=5).text
            for p in html.split('icon-ton">'):
                if 'tm-value">' in p:
                    raw = p.split('tm-value">', 1).pop().split("<", 1).pop(0).replace(",", "").strip()
                    if raw.replace(".", "", 1).isdigit() and 0.5 <= float(raw) <= 500: return round(float(raw) * 45) + 20
        except Exception: pass
    return 0

def cat(d, p, nft=False):
    rows = [[{"text": f"{k} — {next(iter(v))} грн", "callback_data": f"{p}:{k}", "style": "success", "icon_custom_emoji_id": list(v).pop()}] for k, v in d.items()]
    if nft: rows.append([{"text": "Прислать ссылку на свой NFT / Мишку", "callback_data": "link_nft", "style": "primary", "icon_custom_emoji_id": "5368324170671202286"}])
    rows.append([{"text": "⬅️ В главное меню 🏠", "callback_data": "main", "style": "danger"}])
    return {"inline_keyboard": rows}

def order(c, title, price, target):
    now = int(time.time()); oid = f"{c}_{now}"; kop = random.randint(11, 89)
    r = cpay("createInvoice", {"asset": "USDT", "amount": str(round(price / 45.6, 2)), "description": f"{title} -> {target}"})
    inv = r.get("result", {}) if isinstance(r, dict) and r.get("ok") else {}
    ORD.update({oid: {"c": c, "t": title, "p": price, "kop": price * 100 + kop, "ts": now, "u": target, "id": inv.get("invoice_id"), "done": False}})
    rows = [[{"text": "ОПЛАТИТЬ ПЕРЕВОДОМ (КАРТА MONO)", "callback_data": f"card:{oid}", "style": "success", "icon_custom_emoji_id": "5465665476971471368"}]]
    if inv.get("bot_invoice_url"): rows.append([{"text": "ОПЛАТИТЬ АВТОМАТОМ (CRYPTOBOT)", "url": inv.get("bot_invoice_url"), "icon_custom_emoji_id": "5368324170671202286"}])
    rows.extend([[{"text": "ПРОВЕРИТЬ ОПЛАТУ (MONO / CRYPTO)", "callback_data": f"chk:{oid}", "style": "primary", "icon_custom_emoji_id": "5447644880824181073"}], [{"text": "⬅️ В главное меню 🏠", "callback_data": "main", "style": "danger"}]])
    send(c, f"💳 <b>ОПЛАТА ЗАКАЗА</b>\n\n📦 Товар: <b>{title}</b>\n👤 Получатель: <code>{target}</code>\n💰 К оплате: <code>{price}.{kop}</code> <b>грн</b>\n\n⬇️ <i>Выбери способ оплаты ниже:</i>", {"inline_keyboard": rows})

def check_pay(c, oid):
    o = ORD.get(oid)
    if not o or o.get("done"): send(c, "✅ Заказ уже оплачен и в работе!", M_KB); return
    r = cpay("getInvoices", {"invoice_ids": str(o.get("id"))}) if o.get("id") else {}
    it = r.get("result", {}).get("items", []) if isinstance(r, dict) and r.get("ok") else []
    if not ((next(iter(it), {}).get("status") == "paid") or mono_paid(o.get("kop", 0), o.get("ts", 0))): send(c, "⏳ Платёж ещё не поступил (подожди 30 сек и нажми снова)."); return
    o.update({"done": True}); send(c, f"✅ <b>ОПЛАТА ПОДТВЕРЖДЕНА!</b>\n📦 Заказ <b>{o.get('t')}</b> для <code>{o.get('u')}</code> принят в работу (отправка 1–5 мин).", M_KB)
    if CFG.get("adm"): send(CFG.get("adm"), f"🔔 <b>НОВЫЙ ОПЛАЧЕННЫЙ ЗАКАЗ!</b>\n\n📦 Товар: <b>{o.get('t')}</b>\n💰 Сумма: <code>{o.get('kop', 0)/100:.2f}</code> <b>грн</b>\n👤 Получатель: <code>{o.get('u')}</code>", {"inline_keyboard": [[{"text": "✅ ЗАКАЗ ВЫДАН", "callback_data": f"done:{oid}", "style": "success"}]]})

def handle(u):
    m = u.get("message")
    if m:
        c = m.get("chat", {}).get("id"); tx = m.get("text", "").strip()
        if m.get("from", {}).get("username", "").lower() == ADM: CFG.update({"adm": c})
        if tx.startswith("/start") or "главное меню" in tx: ST.pop(c, None); send(c, TXT, M_KB); return
        if "—" in tx: pts = tx.split("—", 1); a, b = pts.pop(0), pts.pop(); p = int("".join(x for x in b if x.isdigit()) or 0); ST.update({c: {"s": "u", "t": a.strip(), "p": p}}); send(c, f"💰 <b>{p} грн</b>\nВведи <b>@username</b>:", B_KB); return
        if c in ST: s = ST.pop(c); order(c, s.get("t"), s.get("p"), tx) if s.get("s") == "u" else (lambda p: (ST.update({c: {"s": "nl"}}), send(c, "❌ <b>Неправильная ссылка!</b> Скинь рабочую ссылку на NFT:", B_KB)) if p == 0 else (ST.update({c: {"s": "u", "t": f"NFT ({tx})", "p": p}}), send(c, f"💰 <b>{p} грн</b>\nВведи <b>@username</b>:", B_KB)))(get_price(tx)); return
        if "Звёзды" in tx: send(c, "⭐️ <b>TELEGRAM STARS</b>", S_KB); return
        if "Premium" in tx: send(c, "👑 <b>TELEGRAM PREMIUM</b>", P_KB); return
        if "Подарки" in tx: send(c, "🎁 <b>ПОДАРКИ</b>", cat(GIFTS, "g")); return
        if "мишки" in tx: send(c, "🧸 <b>ЭКСКЛЮЗИВНЫЕ МИШКИ</b>", cat(EX_BEARS, "b", True)); return
        if "NFT" in tx: send(c, "🖼 <b>NFT-ПОДАРКИ</b>", cat(NFTS, "n", True)); return
