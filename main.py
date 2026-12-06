
import os
import requests

BOT_TOKEN = os.getenv("8851190552:AAHnWhaDkO-moFpIE_gw_1ewiFbgIpkRyRg")
CHAT_ID = os.getenv("8969655998")

def send_message(text):
    if not BOT_TOKEN or not CHAT_ID:
        print("BOT_TOKEN или CHAT_ID не настроены")
        return

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    response = requests.post(
        url,
        data={"chat_id": CHAT_ID, "text": text},
        timeout=20
    )
    response.raise_for_status()

def main():
    print("GIFT SCANNER YOUMATOV запущен")
    send_message("✅ GIFT SCANNER YOUMATOV подключён и работает!")

if __name__ == "__main__":
    main()
