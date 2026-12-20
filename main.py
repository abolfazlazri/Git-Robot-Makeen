import logging
from telegram import Update
from telegram.ext import Application, ContextTypes

from config.settings import BOT_TOKEN
from interfaces.handlers import HandlerRegistry
from utils.database import create_tables
from utils.message import Message

logger = logging.getLogger(__name__)


class FinanceBot:
    """راه‌اندازی و اجرای ربات مدیریت مالی."""

    def __init__(self):
        self.application = None
        self.handler_registry = HandlerRegistry()

    @staticmethod
    async def handle_error(update: object, context: ContextTypes.DEFAULT_TYPE):
        logger.error("Unhandled exception", exc_info=context.error)

        if isinstance(update, Update) and update.effective_message:
            await update.effective_message.reply_text(Message.ERROR)

    def build(self):
        if not BOT_TOKEN:
            raise ValueError("BOT_TOKEN را در فایل .env تنظیم کن.")

        self.application = Application.builder().token(BOT_TOKEN).post_init(create_tables).build()
        self.handler_registry.register(self.application)
        self.application.add_error_handler(self.handle_error)
        return self.application

    def run(self):
        print("Run Robot...")
        self.build().run_polling(poll_interval=2)


if __name__ == "__main__":
    logging.basicConfig(format="%(asctime)s %(levelname)s %(name)s: %(message)s", level=logging.INFO)
    # توکن ربات در آدرس درخواست‌های httpx دیده می‌شود؛ لاگ آن را خاموش نگه می‌داریم.
    logging.getLogger("httpx").setLevel(logging.WARNING)
    FinanceBot().run()
