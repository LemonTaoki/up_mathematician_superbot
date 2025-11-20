# Create a Telethon session string for the userbot
from telethon import TelegramClient
from telethon.sessions import StringSession
import os

api_id = int(input('Enter API_ID: ').strip())
api_hash = input('Enter API_HASH: ').strip()

with TelegramClient(StringSession(), api_id, api_hash) as client:
    print('Please wait, creating session...')
    session_str = client.session.save()
    print('SESSION_STRING=' + session_str)
