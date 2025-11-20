from data.locations import locations

def generate_reply(text):
    low = (text or '').lower()

    for loc in locations:
        if loc.lower() in low:
            return f"Are bhai, {loc} to yahi paas me hi hai UP me!"

    if any(k in low for k in ['solve','integral','derivative','matrix','limit','equation','math']):
        return "Itna bhi mushkil sawal nahi hai bhai! /solve kar ya question seedha puch."

    if 'uno' in low:
        return "UNO khelna hai? /uno likh ke shuru karo."

    return "Seedhi baat karo bhai, faltu mat bolo."
