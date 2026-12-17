# import os
# from dotenv import load_dotenv

# load_dotenv()

# BOT_TOKEN = os.getenv("BOT_TOKEN")

# DB_USER = os.getenv("DB_USER")
# DB_PASSWORD = os.getenv("DB_PASSWORD")
# DB_HOST = os.getenv("DB_HOST")
# DB_PORT = os.getenv("DB_PORT")
# DB_NAME = os.getenv("DB_NAME")

# DATABASE_URL = (
#     f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}"
#     f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
# )



"تغییرات برای رفع باگ ها"


import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy.engine import URL

# مسیر دقیق فایل .env داخل پوشه cofig
ENV_PATH = Path(__file__).resolve().with_name(".env")
load_dotenv(ENV_PATH)

BOT_TOKEN = os.getenv("BOT_TOKEN")

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

# اگر DATABASE_URL مستقیماً در .env تعریف شده باشد، از همان استفاده می‌کنیم.
DATABASE_URL = os.getenv("DATABASE_URL")

# در غیر این صورت، آدرس را از اطلاعات جداگانه دیتابیس می‌سازیم.
if not DATABASE_URL:
    required_values = {
        "DB_USER": DB_USER,
        "DB_PASSWORD": DB_PASSWORD,
        "DB_HOST": DB_HOST,
        "DB_PORT": DB_PORT,
        "DB_NAME": DB_NAME,
    }

    missing_values = [
        name for name, value in required_values.items() if not value
    ]

    if missing_values:
        raise ValueError(
            "تنظیمات دیتابیس ناقص است: " + ", ".join(missing_values)
        )

    DATABASE_URL = URL.create(
        drivername="postgresql+asyncpg",
        username=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=int(DB_PORT),
        database=DB_NAME,
    )



