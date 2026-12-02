import os, time, random, threading, requests
from http.server import HTTPServer, BaseHTTPRequestHandler
S, TOKEN, ADM = chr(47), os.environ.get("BOT_TOKEN", ""), "mandrusya"
URL, API = f"https:{S}{S}t.me{S}{ADM}", f"https:{S}{S}api.telegram.org{S}bot{TOKEN}{S}"
CPAY, MONO_PERS = os.environ.get("CPAY", ""), os.environ.get("MONO_PERS", "")
ST, ORD, MC, PC, CFG = {}, {}, {"ts": 0, "tx": []}, {}, {"adm": 8450729808}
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
def bt(t, st, i=None): return {"text": t, "style": st, **({"icon_custom_emoji_id": i} if i else {})}
BAG = "5249495100039390600"
M_KB = {"keyboard": [[bt("ТГ Звёзды", "primary", "5447644880824181073"), bt("Telegram Premium", "success", "5372981976804366741")], [bt("Подарки", "primary", "5280615440928758599"), bt("Эксклюзивные мишки", "success", "5393388014967735297")], [bt("NFT-подарки", "success", "5424972470023104089"), bt("Поддержка", "danger", "5193180261948339126")]], "resize_keyboard": True}
B_KB = {"keyboard": [[{"text": "⬅️ В главное меню 🏠", "style": "danger"}]], "resize_keyboard": True}
S_KB = {"keyboard": [[bt("50 Stars — 38 грн", "primary", BAG), bt("100 Stars — 76 грн", "primary", BAG)], [bt("250 Stars — 190 грн", "success", BAG), bt("500 Stars — 380 грн", "success", BAG)], [bt("1000 Stars — 760 грн", "success", BAG)], [{"text": "⬅️ В главное меню 🏠", "style": "danger"}]], "resize_keyboard": True}
P_KB = {"keyboard": [[bt("3 МЕСЯЦА — 590 ГРН", "primary", "5465665476971471368"), bt("6 МЕСЯЦЕВ — 790 ГРН", "success", "5372981976804366741")], [bt("1 ГОД — 1430 ГРН", "success", "5424972470023104089")], [{"text": "⬅️ В главное меню 🏠", "style": "danger"}]], "resize_keyboard": True}
TXT = f'<tg-emoji emoji-id="5368324170671202286">⚡️</tg-emoji> <b>RAGE STORE {S}{S} DIGITAL MARKET</b>\nОплата 24/7 (Monobank + CryptoBot).\n\n⭐️ <b>Stars</b> • 👑 <b>Premium</b> • 🎁 <b>Подарки</b> • 🧸 <b>Мишки</b> • 🖼 <b>NFT</b>\n🆘 Админ: @{ADM}\n⬇️ <i>Выбери раздел внизу</i> ⬇️'
GIFTS = {"Сердце (15⭐)": ("", 12, "💝", "5193180261948339126"), "Мишка (15⭐)": ("", 12, "🧸", "5280598054901145762"), "Роза (25⭐)": ("", 20, "🌹", "5940406697737589990"), "Коробка (25⭐)": ("", 20, "🎁", "5280615440928758599"), "🍾 Шампанское (50⭐)": ("", 39, "🍾", ""), "Торт (50⭐)": ("", 39, "🎂", "5280659198055572187"), "Кубок (100⭐)": ("", 78, "🏆", "5406620426954616904"), "Бриллиант (100⭐)": ("", 78, "💎", "5411173242612249646")}
EX_BEARS = {"Toy Bear": ("toybear", 520, "🧸", "5393388014967735297"), "Valentine Bear": ("valentinebear", 240, "💝", "5850500039956239502"), "🎅 Santa Bear": ("santabear", 270, "🎅", ""), "🌷 Spring Bear": ("springbear", 220, "🌷", ""), "🎃 Spooky Bear": ("spookybear", 290, "🎃", ""), "🐰 Easter Bear": ("easterbear", 245, "🐰", "")}
NFTS = {"Plush Pepe": ("plushpepe", 95000, "🐸", "5454303841069588441"), "Durov's Cap": ("durovscap", 22000, "🧢", "5166159334199002346"), "Precious Peach": ("preciouspeach", 9500, "🍑", "5456584112221479756"), "⌚️ Swiss Watch": ("swisswatch", 1450, "⌚️", ""), "Vintage Cigar": ("vintagecigar", 980, "🚬", "5456554077515178737"), "Scared Cat": ("scaredcat", 1250, "🎃", "5165820761927058726"), "Diamond Ring": ("diamondring", 790, "💍", "5402100905883488232"), "Crystal Ball": ("crystalball", 540, "🔮", "5271810272640643747"), "Top Hat": ("tophat", 420, "🎩", "5323337128434755671"), "Berry Box": ("berrybox", 310, "🍸", "5285492664056182813"), "Evil Eye": ("evileye", 260, "🧿", "5453916903170924606"), "Spiced Wine": ("spicedwine", 230, "🍷", "5429410184852171155"), "Homemade Cake": ("homemadecake", 190, "🎂", "5280659198055572187"), "🍬 Candy Cane": ("candycane", 175, "🍬", ""), "Lol Pop": ("lolpop", 160, "🍭", "5262504019108066632")}
def ton_uah():
    now = int(time.time())
    if now - PC.get("ts", 0) > 300:
        try: PC.update({"ts": now, "rate": float(SESS.get("https://coingecko.com", timeout=5).json().get("the-open-network", {}).get("uah", 52.0))})
        except Exception: pass
    return PC.get("rate", 52.0)
def frag_floor(col, fb):
    now = int(time.time()); c = PC.get(col)
    if c and now - c[0] < 300: return c[1]
    try:
        for p in SESS.get(f"https:{S}{S}fragment.com{S}gifts{S}{col}?sort=price_asc&filter=sale", headers={"User-Agent": "Mozilla/5.0"}, timeout=5).text.split('icon-ton">'):
            if 'tm-value">' in p:
                raw = p.split('tm-value">', 1).pop().split("<", 1).pop(0).replace(",", "").strip()
                if raw.replace(".", "", 1).isdigit() and 0.5 <= float(raw) <= 50000: pr = round(float(raw) * ton_uah()) + 20; PC[col] = (now, pr); return pr
    except Exception: pass
    return fb
def get_price(link):
    low = link.lower().strip()
    if ("t.me/nft/" not in low and "://fragment.com" not in low) or "-" not in low.rstrip(S).split(S).pop(): return 0
    slug = low.rstrip(S).split(S).pop(); col = slug.split("-", 1).pop(0)
    for u in (f"https:{S}{S}fragment.com{S}gift{S}{slug}", f"https:{S}{S}fragment.com{S}gifts{S}{col}?sort=price_asc&filter=sale"):
        try:
            for p in SESS.get(u, headers={"User-Agent": "Mozilla/5.0"}, timeout=5).text.split('icon-ton">'):
                if 'tm-value">' in p:
                    raw = p.split('tm-value">', 1).pop().split("<", 1).pop(0).replace(",", "").strip()
                    if raw.replace(".", "", 1).isdigit() and 0.5 <= float(raw) <= 50000: return round(float(raw) * ton_uah()) + 20
        except Exception: pass
    return 0
def cat(d, p, nft=False):
    rows = [[{"text": f"{k} — {frag_floor(col, fb) if nft else fb} грн", "callback_data": f"{p}:{k}", "style": "success", **({"icon_custom_emoji_id": ico} if ico else {})}] for k, (col, fb, _, ico) in d.items()]
    if nft: rows.append([{"text": "Прислать ссылку на свой NFT / Мишку", "callback_data": "link_nft", "style": "primary", "icon_custom_emoji_id": "5244571401070865140"}])
    rows.append([{"text": "⬅️ В главное меню 🏠", "callback_data": "main", "style": "danger"}])
    return {"inline_keyboard": rows}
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
def order(c, title, price, target):
    now = int(time.time()); oid = f"{c}_{now}"; kop = random.randint(11, 89)
    r = cpay("createInvoice", {"asset": "USDT", "amount": str(round(price / 45.6, 2)), "description": f"{title} -> {target}"})
    inv = r.get("result", {}) if isinstance(r, dict) and r.get("ok") else {}
    ORD[oid] = {"c": c, "t": title, "p": price, "kop": price * 100 + kop, "ts": now, "u": target, "id": inv.get("invoice_id"), "done": False}
    rows = [[{"text": "ОПЛАТИТЬ ПЕРЕВОДОМ (КАРТА MONO)", "callback_data": f"card:{oid}", "style": "success", "icon_custom_emoji_id": "4965219701572503640"}]]
    if inv.get("bot_invoice_url"): rows.append([{"text": "ОПЛАТИТЬ АВТОМАТОМ (CRYPTOBOT)", "url": inv.get("bot_invoice_url"), "icon_custom_emoji_id": "5244571401070865140"}])
    rows.extend([[{"text": "ПРОВЕРИТЬ ОПЛАТУ (MONO / CRYPTO)", "callback_data": f"chk:{oid}", "style": "primary", "icon_custom_emoji_id": BAG}], [{"text": "⬅️ В главное меню 🏠", "callback_data": "main", "style": "danger"}]])
    send(c, f"💳 <b>ОПЛАТА ЗАКАЗА</b>\n\n📦 Товар: <b>{title}</b>\n👤 Получатель: <code>{target}</code>\n💰 К оплате: <code>{price}.{kop}</code> <b>грн</b>\n\n⬇️ <i>Выбери способ оплаты ниже:</i>", {"inline_keyboard": rows})
def check_pay(c, oid):
    o = ORD.get(oid)
    if not o or o.get("done"): send(c, "✅ Заказ уже оплачен!", M_KB); return
    r = cpay("getInvoices", {"invoice_ids": str(o.get("id"))}) if o.get("id") else {}
    it = r.get("result", {}).get("items", []) if isinstance(r, dict) and r.get("ok") else []
    if (next(iter(it), {}).get("status") != "paid") and not mono_paid(o.get("kop", 0), o.get("ts", 0)): send(c, "⏳ Платёж ещё не поступил."); return
    o["done"] = True; send(c, f"✅ <b>ОПЛАТА ПОДТВЕРЖДЕНА!</b>\n📦 <b>{o.get('t')}</b> для <code>{o.get('u')}</code> в работе.", M_KB)
    if CFG.get("adm"): send(CFG.get("adm"), f"🔔 <b>НОВЫЙ ЗАКАЗ!</b>\n📦 <b>{o.get('t')}</b> | <code>{o.get('kop', 0)/100:.2f}</code> грн | <code>{o.get('u')}</code>", {"inline_keyboard": [[{"text": "✅ ВЫДАНО", "callback_data": f"done:{oid}", "style": "success"}]]})
def handle(u):
    cb = u.get("callback_query")
    if cb:
        c = cb["message"]["chat"]["id"]; d = cb.get("data", ""); post("answerCallbackQuery", {"callback_query_id": cb["id"]})
        if d == "main": ST.pop(c, None); send(c, TXT, M_KB); return
