from flask import Flask, request
import requests
import os

# Environment Variables
TOKEN = os.getenv("BOT_TOKEN")
WEBHOOK_URL = f"https://<your-render-url>/{TOKEN}"  # Replace with your Render URL
TELEGRAM_API_URL = f"https://api.telegram.org/bot{TOKEN}"

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    return "Bot is running fine ✅"

@app.route(f'/{TOKEN}', methods=['POST'])
def telegram_webhook():
    update = request.get_json()
    if update and "message" in update:
        chat_id = update["message"]["chat"]["id"]
        text = update["message"].get("text", "")
        send_message(chat_id, f"You said: {text}")
    return "OK", 200

def send_message(chat_id, text):
    requests.post(f"{TELEGRAM_API_URL}/sendMessage", json={"chat_id": chat_id, "text": text})

if __name__ == '__main__':
    # Set webhook automatically when deployed
    r = requests.get(f"{TELEGRAM_API_URL}/setWebhook?url={WEBHOOK_URL}")
    print("Webhook setup response:", r.text)
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 10000)))
