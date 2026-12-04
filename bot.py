import os, time, random, threading, requests
from http.server import HTTPServer, BaseHTTPRequestHandler

S, TOKEN, ADM = chr(47), os.environ.get("BOT_TOKEN", ""), "mandrusya"
URL, API = f"https:{S}{S}t.me{S}{ADM}", f"https:{S}{S}api.telegram.org{S}bot{TOKEN}{S}"
CPAY, MONO_PERS = os.environ.get("CPAY", ""), os.environ.get("MONO_PERS", "")
ST, ORD, MC, CFG = {}, {}, {"ts": 0, "tx": []}, {"adm": 8450729808}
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

BAG = "5249495100039390600"
M_KB = {"keyboard": [[bt("ТГ Звёзды", "primary", "5447644880824181073"), bt("Telegram Premium", "success", "5372981976804366741")], [bt("Поддержка", "danger", "5373174941095051646")]], "resize_keyboard": True}
B_KB = {"keyboard": [[{"text": "⬅️ В главное меню 🏠", "style": "danger"}]], "resize_keyboard": True}
S_KB = {"keyboard": [[bt("50 Stars — 38 грн", "primary", BAG), bt("100 Stars — 76 грн", "primary", BAG)], [bt("250 Stars — 190 грн", "success", BAG), bt("500 Stars — 380 грн", "success", BAG)], [bt("1000 Stars — 760 грн", "success", BAG)], [{"text": "⬅️ В главное меню 🏠", "style": "danger"}]], "resize_keyboard": True}
P_KB = {"keyboard": [[bt("3 МЕСЯЦА — 590 ГРН", "primary", "5465665476971471368"), bt("6 МЕСЯЦЕВ — 790 ГРН", "success", "5372981976804366741")], [bt("1 ГОД — 1430 ГРН", "success", "5424972470023104089")], [{"text": "⬅️ В главное меню 🏠", "style": "danger"}]], "resize_keyboard": True}
TXT = f'<tg-emoji emoji-id="5368324170671202286">⚡️</tg-emoji> <b>RAGE STORE {S}{S} DIGITAL MARKET</b>\nОплата 24/7 (Monobank + CryptoBot).\n\n⭐️ <b>Stars</b> • 👑 <b>Premium</b>\n🆘 Админ: @{ADM}\n⬇️ <i>Выбери раздел внизу</i> ⬇️'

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
    if inv.get("bot_invoice_url"): rows.append([{"text": "ОПЛАТИТЬ АВТОМАТОМ (CRYPTOBOT)", "url": inv["bot_invoice_url"], "icon_custom_emoji_id": "5244571401070865140"}])
    rows.extend([[{"text": "ПРОВЕРИТЬ ОПЛАТУ (MONO / CRYPTO)", "callback_data": f"chk:{oid}", "style": "primary", "icon_custom_emoji_id": BAG}], [{"text": "⬅️ В главное меню 🏠", "callback_data": "main", "style": "danger"}]])
    send(c, f"💳 <b>ОПЛАТА ЗАКАЗА</b>\n\n📦 Товар: <b>{title}</b>\n👤 Получатель: <code>{target}</code>\n💰 К оплате: <code>{price}.{kop}</code> <b>грн</b>\n\n⬇️ <i>Выбери способ оплаты ниже:</i>", {"inline_keyboard": rows})

def check_pay(c, oid):
    o = ORD.get(oid)
    if not o or o.get("done"): send(c, "✅ Заказ уже оплачен и в работе!", M_KB); return
    r = cpay("getInvoices", {"invoice_ids": str(o.get("id"))}) if o.get("id") else {}
    it = r.get("result", {}).get("items", []) if isinstance(r, dict) and r.get("ok") else []
    if (next(iter(it), {}).get("status") != "paid") and not mono_paid(o.get("kop", 0), o.get("ts", 0)): send(c, "⏳ Платёж ещё не поступил (подожди 30 сек и нажми снова)."); return
    o["done"] = True; send(c, f"✅ <b>ОПЛАТА ПОДТВЕРЖДЕНА!</b>\n📦 Заказ <b>{o.get('t')}</b> для <code>{o.get('u')}</code> принят в работу.", M_KB)
    if CFG.get("adm"): send(CFG.get("adm"), f"🔔 <b>НОВЫЙ ЗАКАЗ!</b>\n📦 <b>{o.get('t')}</b> | <code>{o.get('kop', 0)/100:.2f}</code> грн | <code>{o.get('u')}</code>", {"inline_keyboard": [[{"text": "✅ ВЫДАНО", "callback_data": f"done:{oid}", "style": "success"}]]})

def handle(u):
    cb = u.get("callback_query")
    if cb:
        c = cb["message"]["chat"]["id"]; d = cb.get("data", ""); post("answerCallbackQuery", {"callback_query_id": cb["id"]})
        if d == "main": ST.pop(c, None); send(c, TXT, M_KB); return
        if d.startswith("card:"): _, oid = d.split(":", 1); o = ORD.get(oid); send(c, f"💳 <b>РЕКВИЗИТЫ MONOBANK</b>\n\n💳 Карта: <code>4874 0700 2382 7379</code>\n💰 Сумма: <code>{o.get('kop', 0)/100:.2f}</code> <b>грн</b>\n\n<i>Переведи ровно с копейками и нажми «ПРОВЕРИТЬ ОПЛАТУ»!</i>") if o else None; return
        if d.startswith("done:"): _, oid = d.split(":", 1); o = ORD.get(oid); (send(c, "✅ <b>Отмечено как выдано!</b>"), send(o.get("c"), f"🎉 <b>ВАШ ЗАКАЗ ВЫДАН!</b>\n📦 <b>{o.get('t')}</b> отправлен на <code>{o.get('u')}</code>.", M_KB)) if o else None; return
        if d.startswith("chk:"): _, oid = d.split(":", 1); check_pay(c, oid); return
        return
    m = u.get("message")
    if not m: return
    c = m["chat"]["id"]; tx = m.get("text", "").strip()
    if tx.startswith("/start") or "главное меню" in tx: ST.pop(c, None); send(c, TXT, M_KB); return
    if "Звёзды" in tx: send(c, "⭐️ <b>TELEGRAM STARS</b>", S_KB); return
    if "Premium" in tx: send(c, "👑 <b>TELEGRAM PREMIUM</b>", P_KB); return
    if "Поддержка" in tx: send(c, f"🆘 @{ADM}", {"inline_keyboard": [[{"text": f"🆘 НАПИСАТЬ (@{ADM})", "url": URL}]]}); return
    if "—" in tx: a, b = tx.split("—", 1); p = int("".join(x for x in b if x.isdigit()) or 0); ST[c] = {"t": a.strip(), "p": p}; send(c, f"💰 <b>{p} грн</b>\nВведи <b>@username</b>:", B_KB); return
    if c in ST: s = ST.pop(c); order(c, s["t"], s["p"], tx)
