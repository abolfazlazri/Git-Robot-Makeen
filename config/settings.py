import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

# مثال: postgresql+asyncpg://user:password@localhost:5432/finance_bot
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL را در فایل .env تنظیم کن.")
