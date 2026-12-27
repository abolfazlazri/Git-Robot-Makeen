import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

ADMIN_IDS = [int(item) for item in os.getenv("ADMIN_IDS", "").replace(" ", "").split(",") if item.isdigit()]

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL را در فایل .env تنظیم کن.")

BASE_DIR = Path(__file__).resolve().parent.parent
CHART_FONT_PATH = BASE_DIR / os.getenv("CHART_FONT_PATH", "fonts/font.ttf")
