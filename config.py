import os

# Put your keys as environment variables or paste here for quick testing (not recommended)
BOT_TOKEN = os.getenv('TELEGRAM_TOKEN', '')
OPENAI_API_KEY = os.getenv('', '')
DB_PATH = os.getenv('DB_PATH', 'data/localities.sqlite')
ANGRY_LEVEL = float(os.getenv('ANGRY_LEVEL', 0.8))

# Userbot (VC Music) config - TELETHON
API_ID = int(os.getenv('', '0'))   # get from my.telegram.org
API_HASH = os.getenv('', '')
SESSION_STRING = os.getenv('SESSION_STRING', '')  # or provide phone and create session
