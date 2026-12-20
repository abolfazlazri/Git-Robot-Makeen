
import logging
import os
from dotenv import load_dotenv
from telegram.ext import Application
from interfaces.error_handler import handle_error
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
        self.application.add_error_handler(handle_error)
        return self.application

    def run(self):
        application = self.build()
        print("running bot...")
        application.run_polling()


if __name__ == "__main__":
    logging.basicConfig(
        format="%(asctime)s %(levelname)s %(name)s: %(message)s", level=logging.INFO)
    # توکن در URL درخواست‌های httpx دیده می‌شود؛ لاگ آن را خاموش نگه می‌داریم.
    logging.getLogger("httpx").setLevel(logging.WARNING)
    FinanceBot().run()
