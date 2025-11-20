from telegram.ext import Application, CommandHandler, MessageHandler, filters
from config import BOT_TOKEN
from bot_logic.responses import generate_reply
from bot_logic.music import play_music
from bot_logic.library import library_info
from bot_logic.images import send_character_image
from bot_logic.uno import start_uno, play_uno
from utils.logger import log_message

async def start(update, context):
    await update.message.reply_text("Arre haan bolo, kya chahiye?")

async def handle_message(update, context):
    text = update.message.text or ''
    log_message(text)

    low = text.lower()
    # Naruto images
    if "shikamaru" in low:
        return await send_character_image(update, "shikamaru")
    if "temari" in low:
        return await send_character_image(update, "temari")

    # Miraculous library shortcut
    if low.startswith("/library") or "miraculous" in low:
        return await library_info(update, context)

    reply = generate_reply(text)
    await update.message.reply_text(reply)

async def music_cmd(update, context):
    if len(context.args) == 0:
        return await update.message.reply_text("Gaana ka naam do bhai!")
    query = " ".join(context.args)
    await play_music(update, query)

async def library_cmd(update, context):
    await library_info(update, context)

async def start_uno_cmd(update, context):
    await start_uno(update)

async def play_uno_cmd(update, context):
    await play_uno(update, context)

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("music", music_cmd))
    app.add_handler(CommandHandler("library", library_cmd))
    app.add_handler(CommandHandler("uno", start_uno_cmd))
    app.add_handler(CommandHandler("play", play_uno_cmd))

    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("Bot running...")
    app.run_polling()

if __name__ == "__main__":
    main()
