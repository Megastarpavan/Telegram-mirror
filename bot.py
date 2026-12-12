import os, re, threading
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

client = TelegramClient(StringSession(SESSION), API_ID, API_HASH)

def clean_text(text):
    if not text:
        return ""
    # 1. Link hatayo
    text = re.sub(r'https?://\S+|www\.\S+|t\.me/\S+', '', text)
    # 2. @username hatayo
    text = re.sub(r'@\w+', '', text)
    # 3. Extra khali line hatayo
    text = re.sub(r'\n\s*\n', '\n\n', text)
    return text.strip()

def translate_text(text):
    if not text:
        return text
    try:
        # Pehle Marathi / English / koi bhi bhasha -> Hindi me karo
        translated = GoogleTranslator(source='auto', target='hi').translate(text)
        return translated
    except Exception as e:
        print(f"Translate fail: {e}")
        return text

@client.on(events.NewMessage(chats=SOURCE))
async def handler(event):
    try:
        raw = event.raw_text or ""
        clean = clean_text(raw)
        print(f"Original: {raw[:80]}")
        print(f"Cleaned: {clean[:80]}")
        if clean:
            new_text = translate_text(clean)
            print(f"Translated: {new_text[:80]}")
        else:
            new_text = ""

        if event.media:
            await client.send_file(DEST, event.media, caption=new_text)
        elif new_text:
            await client.send_message(DEST, new_text)
        print("Sent to DEST")
    except Exception as e:
        print(f"Error: {e}")

print("Bot Starting...")
client.start()
client.run_until_disconnected()
