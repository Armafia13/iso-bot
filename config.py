import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))
RESIDENCE_INVITE = os.getenv("RESIDENCE_INVITE")

TRIBUTE_LINKS = {
    "residence": os.getenv("TRIBUTE_RESIDENCE", "https://tribute.tg/"),
    "matrix":    os.getenv("TRIBUTE_MATRIX",    "https://tribute.tg/"),
    "all_in":    os.getenv("TRIBUTE_ALL_IN",     "https://tribute.tg/"),
    "consult":   os.getenv("TRIBUTE_CONSULT",    "https://tribute.tg/"),
}
