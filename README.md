# ربات مدیریت مالی

## نصب و اجرا
1. `pip install -r requirements.txt`
2. فایل `.env.example` را به `.env` کپی کن و `BOT_TOKEN` و `DATABASE_URL` را پر کن. برای فعال شدن پنل ادمین، آیدی عددی تلگرام ادمین‌ها را در `ADMIN_IDS` بنویس (با ویرگول جدا کن) و در ربات `/admin` را بزن.
3. `python main.py`

جدول‌ها هنگام اجرا به‌طور خودکار ساخته می‌شوند.

## ساختار پروژه
- `main.py` — راه‌اندازی ربات (کلاس `FinanceBot`)
- `interfaces/handlers` — هندلرهای تلگرام (هر بخش یک کلاس)
- `interfaces/keyboards` — صفحه‌کلیدها
- `services` — منطق برنامه
- `repositories` — دسترسی به دیتابیس (`interfaces` + `implementations`)
- `models`, `enums`, `config`, `utils`
