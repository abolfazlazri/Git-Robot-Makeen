
import os
from dotenv import load_dotenv
from telegram.ext import Application
from interfaces.handlers import HandlerRegistry
from main_models import create_tables


class FinanceBot:
    """راه‌اندازی و اجرای ربات مدیریت مالی."""

    def __init__(self):
        self.application = None
        self.handler_registry = HandlerRegistry()

    @staticmethod
    def load_token():
        load_dotenv()
        token = os.getenv("BOT_TOKEN")
        if not token or token == "PUT_YOUR_TELEGRAM_BOT_TOKEN_HERE":
            raise ValueError("توکن را در فایل .env تنظیم کن.")
        return token

    def build(self):
        token = self.load_token()
        self.application = Application.builder().token(token).post_init(create_tables).build()
        self.handler_registry.register(self.application)
        return self.application

    def run(self):
        application = self.build()
        print("Finance Bot is running...")
        application.run_polling()


if __name__ == "__main__":
    FinanceBot().run()