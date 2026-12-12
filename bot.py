import os, asyncio, threading
from flask import Flask
from telethon import TelegramClient, events
from deep_translator import GoogleTranslator

# --- Render ko zinda rakhne ke liye ---
app = Flask(__name__)
@app.route('/')
def home():
    return "Bot is Running!"

def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

threading.Thread(target=run_flask, daemon=True).start()

# --- Telegram Settings ---
API_ID = int(os.environ.get("API_ID", "0"))
API_HASH = os.environ.get("API_HASH", "")
SESSION = os.environ.get("STRING_SESSION", "")
SOURCE = os
