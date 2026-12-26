import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

# آیدی عددی تلگرام ادمین‌ها، جداشده با ویرگول. مثال: 123456789,987654321
ADMIN_IDS = [int(item) for item in os.getenv("ADMIN_IDS", "").replace(" ", "").split(",") if item.isdigit()]

# مثال: postgresql+asyncpg://user:password@localhost:5432/finance_bot
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL را در فایل .env تنظیم کن.")

# فونت نمودارها. برای عوض کردن فونت، فایل .ttf خودت را داخل پوشه‌ی fonts بگذار
# و نامش را در .env بنویس (مثلاً CHART_FONT_PATH=fonts/Vazirmatn.ttf).
# مسیر نسبی از پوشه‌ی اصلی پروژه حساب می‌شود؛ مسیر کامل هم قبول است.
BASE_DIR = Path(__file__).resolve().parent.parent
CHART_FONT_PATH = BASE_DIR / os.getenv("CHART_FONT_PATH", "fonts/font.ttf")
