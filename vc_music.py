# Telethon + PyTgCalls based VC music streaming userbot
import os
import asyncio
from telethon import TelegramClient, events
from telethon.sessions import StringSession
from pytgcalls import PyTgCalls, idle
from pytgcalls.types import Update
from pytgcalls.types.input_stream import InputAudioStream
from pytgcalls.types.input_stream import AudioPiped
import yt_dlp
import shutil

API_ID = int(os.getenv('TG_API_ID', '0'))
API_HASH = os.getenv('TG_API_HASH', '')
SESSION = os.getenv('SESSION_STRING', '')

if not SESSION:
    print('SESSION_STRING not set. Run create_session.py to generate one.')
    exit(1)

client = TelegramClient(StringSession(SESSION), API_ID, API_HASH)
pytg = PyTgCalls(client)

async def join_and_play(chat_id, query):
    # Download audio using yt-dlp to /tmp/stream.mp3
    out = '/tmp/stream.mp3'
    ydl_opts = {'format':'bestaudio/best','outtmpl':out,'noplaylist':True,'quiet':True}
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(f'ytsearch:{query}', download=True)
    # join group call and play
    await pytg.join_group_call(chat_id, AudioPiped(out))
    print('Started streaming', out)

@client.on(events.NewMessage(pattern='/vcplay (.*)'))
async def handler(event):
    query = event.pattern_match.group(1)
    chat_id = event.chat_id
    await event.reply('Gaana baj raha hai bhai: ' + query)
    await join_and_play(chat_id, query)

async def main():
    await client.start()
    await pytg.start()
    print('Userbot running...')
    await idle()

if __name__ == '__main__':
    asyncio.get_event_loop().run_until_complete(main())
