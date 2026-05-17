import os
from dotenv import load_dotenv

# .env faylini config.py turgan papkadan aniq topib olish
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))

BOT_TOKEN = os.getenv("BOT_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN is not set in .env file.")
if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is not set in .env file.")
