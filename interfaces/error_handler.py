import logging

from telegram import Update
from telegram.error import NetworkError, TimedOut
from telegram.ext import ContextTypes

logger = logging.getLogger(__name__)


async def handle_error(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    """هر استثنای مدیریت‌نشده در handlerها: لاگ کامل + پیام کوتاه به کاربر.

    خطاهای گذرای شبکه فقط لاگ می‌شوند؛ به کاربر پیام نمی‌دهیم چون خود
    کتابخانه دوباره تلاش می‌کند و پیام خطا فقط شلوغی ایجاد می‌کند.
    """
    if isinstance(context.error, (NetworkError, TimedOut)):
        logger.warning("Transient network error: %s", context.error)
        return

    logger.error("Unhandled exception while handling an update", exc_info=context.error)

    if isinstance(update, Update) and update.effective_message is not None:
        try:
            await update.effective_message.reply_text(
                "خطای غیرمنتظره‌ای رخ داد. لطفاً دوباره تلاش کن.")
        except Exception:
            logger.exception("Could not notify the user about the error")
