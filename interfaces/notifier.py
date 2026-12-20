import logging

logger = logging.getLogger(__name__)


class Notifier:
    """ارسال پیام به یک کاربر دیگر؛ اگر نشد فقط لاگ می‌شود و عملیات اصلی خراب نمی‌شود."""

    @staticmethod
    async def send(bot, tel_id, text):
        if not tel_id:
            return False
        try:
            await bot.send_message(chat_id=int(tel_id), text=text)
            return True
        except Exception as error:
            logger.warning("Notification to %s failed: %s", tel_id, error)
            return False
