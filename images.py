import os
from telegram import InputFile

async def send_character_image(update, character):
    # images must be placed in images/ directory with names shikamaru.jpg, temari.jpg
    path = os.path.join('images', f"{character}.jpg")
    if not os.path.exists(path):
        return await update.message.reply_text("Image missing hai bhai! Images folder me shikamaru.jpg/temari.jpg daal.")
    await update.message.reply_photo(photo=InputFile(path))
