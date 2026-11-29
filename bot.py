import os, time, random, threading, requests
from http.server import HTTPServer, BaseHTTPRequestHandler

S, TOKEN, ADM = chr(47), os.environ.get("BOT_TOKEN", ""), "mandrusya"
URL, API = f"https:{S}{S}t.me{S}{ADM}", f"https:{S}{S}api.telegram.org{S}bot{TOKEN}{S}"
CPAY, MONO_PERS = os.environ.get("CPAY", ""), os.environ.get("MONO_PERS", "")
ST, ORD, MC, CFG = {}, {}, {"ts": 0, "tx": []}, {"adm": 0}
SESS = requests.Session()

def post(m, d):
    try: return SESS.post(API + m, json=d, timeout=15).json()
    except Exception: return {}

def send(c, t, k=None): post("sendMessage", {"chat_id": c, "text": t, "parse_mode": "HTML", **({"reply_markup": k} if k else {})})
def bt(t, st, i): return {"text": t, "style": st, "icon_custom_emoji_id": i}

M_KB = {"keyboard": [[bt("ТГ Звёзды", "primary", "5447644880824181073"), bt("Telegram Premium", "success", "5372981976804366741")], [bt("Подарки", "primary", "5373032425667498601"), bt("Эксклюзивные мишки", "success", "5370838923828209944")], [bt("NFT-подарки", "success", "5424972470023104089"), bt("Поддержка", "danger", "5373174941095051646")]], "resize_keyboard": True}
B_KB = {"keyboard": [[{"text": "⬅️ В главное меню 🏠", "style": "danger"}]], "resize_keyboard": True}
S_KB = {"keyboard": [[bt("50 Stars — 38 грн", "primary", "5447644880824181073"), bt("100 Stars — 76 грн", "primary", "5447644880824181073")], [bt("250 Stars — 190 грн", "success", "5424972470023104089"), bt("500 Stars — 380 грн", "success", "5424972470023104089")], [bt("1000 Stars — 760 грн", "success", "5372981976804366741")], [{"text": "⬅️ В главное меню 🏠", "style": "danger"}]], "resize_keyboard": True}
P_KB = {"keyboard": [[bt("3 МЕСЯЦА — 590 ГРН", "primary", "5465665476971471368"), bt("6 МЕСЯЦЕВ — 790 ГРН", "success", "5372981976804366741")], [bt("1 ГОД — 1430 ГРН", "success", "5424972470023104089")], [{"text": "⬅️ В главное меню 🏠", "style": "danger"}]], "resize_keyboard": True}
TXT = f'<tg-emoji emoji-id="5368324170671202286">⚡️</tg-emoji> <b>RAGE STORE // DIGITAL MARKET</b>\nОплата 24/7 (Monobank + CryptoBot).\n\n⭐️ <b>Stars</b> • 👑 <b>Premium</b> • 🎁 <b>Подарки</b> • 🧸 <b>Мишки</b> • 🖼 <b>NFT</b>\n🆘 Админ: @{ADM}\n⬇️ <i>Выбери раздел внизу</i> ⬇️'

GIFTS = {"💝 Сердце (15⭐)": (12, "💝"), "🧸 Мишка (15⭐)": (12, "🧸"), "🌹 Роза (25⭐)": (20, "🌹"), "🎁 Коробка (25⭐)": (20, "🎁"), "🍾 Шампанское (50⭐)": (39, "🍾"), "🎂 Торт (50⭐)": (39, "🎂"), "🏆 Кубок (100⭐)": (78, "🏆"), "💎 Бриллиант (100⭐)": (78, "💎")}
EX_BEARS = {"🧸 Toy Bear": (470, "🧸"), "💝 Valentine Bear": (210, "💝"), "🎅 Santa Bear": (240, "🎅"), "🌷 Spring Bear": (195, "🌷"), "🎃 Spooky Bear": (260, "🎃"), "🐰 Easter Bear": (220, "🐰")}
NFTS = {"🐸 Plush Pepe": (1730, "🐸"), "🧢 Durov's Cap": (1190, "🧢"), "🍑 Precious Peach": (650, "🍑"), "🚬 Vintage Cigar": (360, "🚬"), "📅 Homemade Cake": (135, "🎂"), "🍭 Lol Pop": (120, "🍭"), "🎃 Scared Cat": (360, "🎃"), "🔮 Crystal Ball": (270, "🔮"), "⌚️ Swiss Watch": (515, "⌚️"), "💍 Diamond Ring": (335, "💍")}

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
    slug = low.rstrip(S).split(S).pop(); col = slug.split("-", 1)[0]
    for u in (f"https:{S}{S}fragment.com{S}gift{S}{slug}", f"https:{S}{S}fragment.com{S}gifts{S}{col}?sort=price_asc&filter=sale"):
        try:
            html = SESS.get(u, headers={"User-Agent": "Mozilla/5.0"}, timeout=5).text
            for p in html.split('icon-ton">'):
                if 'tm-value">' in p:
                    raw = p.split('tm-value">', 1)[1].split("<", 1)[0].replace(",", "").strip()
                    if raw.replace(".", "", 1).isdigit() and 0.5 <= float(raw) <= 500: return round(float(raw) * 45) + 20
        except Exception: pass
    return 0

def cat(d, p, nft=False):
    rows = [[{"text": f"{k} — {v[0]} грн", "callback_data": f"{p}:{k}", "style": "success"}] for k, v in d.items()]
    if nft: rows.append([{"text": "🔗 Прислать ссылку на свой NFT / Мишку", "callback_data": "link_nft", "style": "primary"}])
    rows.append([{"text": "⬅️ В главное меню 🏠", "callback_data": "main", "style": "danger"}])
    return {"inline_keyboard": rows}

def order(c, title, price, target):
    now = int(time.time()); oid = f"{c}_{now}"; kop = random.randint(11, 89)
    r = cpay("createInvoice", {"asset": "USDT", "amount": str(round(price / 45.6, 2)), "description": f"{title} -> {target}"})
    inv = r.get("result", {}) if isinstance(r, dict) and r.get("ok") else {}
    ORD.update({oid: {"c": c, "t": title, "p": price, "kop": price * 100 + kop, "ts": now, "u": target, "id": inv.get("invoice_id"), "done": False}})
    rows = [[{"text": "💳 ОПЛАТИТЬ ПЕРЕВОДОМ (КАРТА MONO)", "callback_data": f"card:{oid}", "style": "success"}]]
    if inv.get("bot_invoice_url"): rows.append([{"text": "⚡️ ОПЛАТИТЬ АВТОМАТОМ (CRYPTOBOT)", "url": inv["bot_invoice_url"]}])
    rows.extend([[{"text": "🔄 ПРОВЕРИТЬ ОПЛАТУ (MONO / CRYPTO)", "callback_data": f"chk:{oid}", "style": "primary"}], [{"text": "⬅️ В главное меню 🏠", "callback_data": "main", "style": "danger"}]])
    send(c, f"💳 <b>ОПЛАТА ЗАКАЗА</b>\n\n📦 Товар: <b>{title}</b>\n👤 Получатель: <code>{target}</code>\n💰 К оплате: <code>{price}.{kop}</code> <b>грн</b>\n\n⬇️ <i>Выбери способ оплаты ниже:</i>", {"inline_keyboard": rows})

def handle(u):
    if "callback_query" in u:
        cb = u["callback_query"]; c = cb["message"]["chat"]["id"]; d = cb.get("data", ""); post("answerCallbackQuery", {"callback_query_id": cb["id"]})
        if d == "main": ST.pop(c, None); send(c, TXT, M_KB); return
        if d == "link_nft": ST[c] = {"s": "nl"}; send(c, "🔗 Пришли ссылку на NFT или мишку:", B_KB); return
        if d.startswith("card:"): o = ORD.get(d.split(":", 1)[1]); send(c, f"💳 <b>РЕКВИЗИТЫ MONOBANK</b>\n\n💳 Карта: <code>4874 0700 2382 7379</code>\n💰 Сумма: <code>{o['kop']/100:.2f}</code> <b>грн</b>\n\n<i>Переведи ровно с копейками и нажми «🔄 ПРОВЕРИТЬ ОПЛАТУ»!</i>") if o else None; return
        if d.startswith("done:"):
            o = ORD.get(d.split(":", 1)[1])
            if o: send(c, "✅ <b>Отмечено как выдано!</b> Клиент уведомлён."); send(o["c"], f"🎉 <b>ВАШ ЗАКАЗ ВЫДАН!</b>\n📦 <b>{o['t']}</b> отправлен на <code>{o['u']}</code>.\nСпасибо за покупку!", M_KB)
            return
        if d.startswith("chk:"):
            oid = d.split(":", 1)[1]; o = ORD.get(oid)
            if not o or o.get("done"): send(c, "✅ Заказ уже оплачен и в работе!", M_KB); return
            r = cpay("getInvoices", {"invoice_ids": str(o.get("id"))}) if o.get("id") else {}
            it = r.get("result", {}).get("items", []) if isinstance(r, dict) and r.get("ok") else []
            if (it and it[0].get("status") == "paid") or mono_paid(o["kop"], o["ts"]):
                o["done"] = True; send(c, f"✅ <b>ОПЛАТА ПОДТВЕРЖДЕНА!</b>\n📦 Заказ <b>{o['t']}</b> для <code>{o['u']}</code> принят в работу (отправка 1–5 мин).", M_KB)
                if CFG["adm"]: send(CFG["adm"], f"🔔 <b>НОВЫЙ ОПЛАЧЕННЫЙ ЗАКАЗ!</b>\n\n📦 Товар: <b>{o['t']}</b>\n💰 Сумма: <code>{o['kop']/100:.2f}</code> <b>грн</b>\n👤 Получатель: <code>{o['u']}</code>", {"inline_keyboard": [[{"text": "✅ ЗАКАЗ ВЫДАН", "callback_data": f"done:{oid}", "style": "success"}]]})
            else: send(c, "⏳ Платёж ещё не поступил (подожди 30 сек и нажми снова).")
            return
        if ":" in d: p, k = d.split(":", 1); src = EX_BEARS if p == "b" else (GIFTS if p == "g" else NFTS); price, emo = src.get(k, (12, "🎁")); post("sendMessage", {"chat_id": c, "text": emo}); ST[c] = {"s": "u", "t": k, "p": price}; send(c, f"💰 <b>{price} грн</b>\nВведи <b>@username</b>:", B_KB)
        return
    m = u.get("message")
    if not m: return
    c = m["chat"]["id"]; tx = m.get("text", "").strip()
    if m.get("from", {}).get("username", "").lower() == ADM: CFG["adm"] = c
    if tx.startswith("/start") or "главное меню" in tx: ST.pop(c, None); send(c, TXT, M_KB); return
    if "Звёзды" in tx: send(c, "⭐️ <b>TELEGRAM STARS</b>", S_KB); return
    if "Premium" in tx: send(c, "👑 <b>TELEGRAM PREMIUM</b>", P_KB); return
    if "Подарки" in tx: send(c, "🎁 <b>ПОДАРКИ</b>", cat(GIFTS, "g")); return
    if "мишки" in tx: send(c, "🧸 <b>ЭКСКЛЮЗИВНЫЕ МИШКИ</b>", cat(EX_BEARS, "b", True)); return
    if "NFT" in tx: send(c, "🖼 <b>NFT-ПОДАРКИ</b>", cat(NFTS, "n", True)); return
    if "Поддержка" in tx: send(c, f"🆘 @{ADM}", {"inline_keyboard": [[{"text": f"🆘 НАПИСАТЬ (@{ADM})", "url": URL}]]}); return
    if "—" in tx and "грн" in tx.lower(): parts = tx.split("—", 1); p = int("".join(x for x in parts[1] if x.isdigit())); ST[c] = {"s": "u", "t": parts[0].strip(), "p": p}; send(c, f"💰 <b>{p} грн</b>\nВведи <b>@username</b>:", B_KB); return
    if c in ST:
        s = ST.pop(c)
        if s.get("s") == "u": order(c, s["t"], s["p"], tx)
        else: p = get_price(tx); send(c, "❌ <b>Неправильная ссылка!</b> Скинь рабочую ссылку на NFT:", B_KB) if p == 0 else (ST.update({c: {"s": "u", "t": f"NFT ({tx})", "p": p}}), send(c, f"💰 <b>{p} грн</b>\nВведи <b>@username</b>:", B_KB))

class H(BaseHTTPRequestHandler):
    def do_GET(self): self.send_response(200); self.end_headers(); self.wfile.write(b"OK")
    def log_message(self, *a): pass

def loop():
