import json
from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from data.miraculous_data import LADYBUG_DATA

async def library_info(update, context):
    msg = "📚 *Miraculous Ladybug Library*\n\n"
    for name, info in LADYBUG_DATA.items():
        msg += f"*{name}*: {info}\n\n"
    await update.message.reply_markdown(msg)
