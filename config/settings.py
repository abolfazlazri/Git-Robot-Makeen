import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

# مثال: postgresql+asyncpg://user:password@localhost:5432/finance_bot
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
<<<<<<< HEAD
    raise ValueError("DATABASE_URL را در فایل .env تنظیم کن.")
=======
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
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
