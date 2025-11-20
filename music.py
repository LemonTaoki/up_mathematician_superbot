import yt_dlp
from telegram import InputFile
import os

async def play_music(update, query):
    await update.message.reply_text(f"Thoda ruk bhai, '{query}' download ho raha hai...")
    outtmpl = os.path.join('/tmp', 'music.%(ext)s')
    opts = {
        'format': 'bestaudio/best',
        'outtmpl': outtmpl,
        'noplaylist': True,
        'quiet': True,
    }
    try:
        with yt_dlp.YoutubeDL(opts) as ydl:
            info = ydl.extract_info(f"ytsearch:{query}", download=True)
            entry = info.get('entries', [info])[0]
            file = ydl.prepare_filename(entry)
        await update.message.reply_audio(audio=InputFile(file))
    except Exception as e:
        await update.message.reply_text("Gaana download nahi hua bhai, kuch gadbad hai.")
