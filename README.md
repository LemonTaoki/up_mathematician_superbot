UP Mathematician Superbot + VC Music Userbot (combined)
-----------------------------------------------------
This package contains:
- app.py : Telegram bot (Bot API) with UP-math personality, music download, library, images, UNO.
- userbot/ : Telethon + PyTgCalls userbot to stream music into Voice Chats (VCs).

IMPORTANT NOTES:
- VC music requires USERBOT (your Telegram account) and session string. Read userbot/README_USERBOT.md.
- To get API_ID/API_HASH: https://my.telegram.org -> API development tools
- To create SESSION_STRING: run userbot/create_session.py and follow prompts (phone + OTP).

Quick run:
1. pip install -r requirements.txt
2. Set env vars:
   - TELEGRAM_TOKEN (for bot)
   - TG_API_ID, TG_API_HASH, SESSION_STRING (for userbot)
3. Run bot: python app.py
4. In another terminal run userbot: python userbot/vc_music.py
5. In a group where you are admin and a voice chat is active, send via your user account:
   /vcplay <song name>

SECURITY:
- The userbot uses your personal account. Keep SESSION_STRING secret.
- Don't share your phone OTP or session string.
