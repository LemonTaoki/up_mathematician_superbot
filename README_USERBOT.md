TELETHON + PyTgCalls VC MUSIC USERBOT
------------------------------------
This is a userbot (runs on a real Telegram account) that can join Voice Chats (Group Calls)
and stream music into them. THIS IS NOT A BOT ACCOUNT.

IMPORTANT:
- You need API_ID and API_HASH from https://my.telegram.org
- You will generate a session string (or login with phone) that represents your account.
- Running this means your personal account is used to connect; keep the session secure.

Quick steps:
1. Install requirements: pip install -r requirements.txt
2. Set env vars: TG_API_ID, TG_API_HASH, SESSION_STRING (optional)
3. Run: python userbot/vc_music.py
4. Use bot commands inside your Telegram chats to control playback.

To get SESSION_STRING:
- Run `python userbot/create_session.py` and follow prompts (phone + OTP).
- That script will print a session string; copy it to SESSION_STRING env var.
