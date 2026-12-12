import os, threading
from flask import Flask
from telethon import TelegramClient, events
from telethon.sessions import StringSession
from deep_translator import GoogleTranslator

app = Flask(__name__)
@app.route('/')
def home():
    return "Bot is Running!"

def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

threading.Thread(target=run_flask, daemon=True).start()

API_ID = int(os.environ.get("API_ID", "0"))
API_HASH = os.environ.get("API_HASH", "")
SESSION = os.environ.get("STRING_SESSION", "")
SOURCE = os.environ.get("SOURCE", "")
DEST = os.environ.get("DEST", "")

print(f"SOURCE: {SOURCE} | DEST: {DEST}")

client = TelegramClient(StringSession(SESSION), API_ID, API_HASH)

def translate_text(text):
    try:
        if not text:
            return text
        return GoogleTranslator(source='auto', target='hi').translate(text)
    except Exception as e:
        print(f"Translate fail: {e}")
        return text

@client.on(events.NewMessage(chats=SOURCE))
async def handler(event):
    try:
        text = event.raw_text
        print(f"New msg: {text[:50]}")
        if text:
            new_text = translate_text(text)
            await client.send_message(DEST, new_text)
        elif event.media:
            await client.send_file(DEST, event.media, caption=translate_text(event.text or ""))
        print("Sent to DEST")
    except Exception as e:
        print(f"Error: {e}")

print("Bot Starting...")
client.start()
client.run_until_disconnected()
