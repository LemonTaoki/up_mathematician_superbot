import random

UNO_COLORS = ["Red", "Blue", "Green", "Yellow"]
UNO_VALUES = ["0","1","2","3","4","5","6","7","8","9","Skip","Reverse","+2"]
PLAYER_HANDS = {}

async def start_uno(update):
    user = update.message.from_user.id
    # give 5 random cards as tuples color+value
    hand = [f"{random.choice(UNO_COLORS)} {random.choice(UNO_VALUES)}" for _ in range(5)]
    PLAYER_HANDS[user] = hand
    await update.message.reply_text(f"UNO Game Started! Tumhare cards: {hand}")

async def play_uno(update, context):
    user = update.message.from_user.id
    if user not in PLAYER_HANDS:
        return await update.message.reply_text("Pehle /uno likho! Game start karo.")
    # player plays a random card
    played = random.choice(PLAYER_HANDS[user])
    PLAYER_HANDS[user].remove(played)
    await update.message.reply_text(f"Tumne card nikala: {played}. Bachi cards: {PLAYER_HANDS[user]}")
