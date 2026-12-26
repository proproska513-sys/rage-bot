
import os
import requests
import time

TOKEN = os.environ["BOT_TOKEN"]
API = f"https://api.telegram.org/bot{TOKEN}"

offset = 0

print("New bot started")

while True:
    try:
        data = requests.get(
            f"{API}/getUpdates",
            params={"offset": offset, "timeout": 30},
            timeout=35
        ).json()

        for update in data.get("result", []):
            offset = update["update_id"] + 1
            message = update.get("message", {})
            chat_id = message.get("chat", {}).get("id")
            text = message.get("text", "")

            if chat_id and text == "/start":
                requests.post(
                    f"{API}/sendMessage",
                    json={
                        "chat_id": chat_id,
                        "text": "Привет! Новый бот работает. Магазин пока настраивается."
                    }
                )

    except Exception as error:
        print("ERROR:", error)
        time.sleep(3)
