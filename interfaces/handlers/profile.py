import logging
from telegram import Update
from telegram.ext import ContextTypes, ConversationHandler, CommandHandler, MessageHandler, filters

from interfaces.keyboards.main_menu import MainMenu
from interfaces.keyboards.settings import SettingsMenu
from interfaces.session import require_login
from repositories.implementations.user_repository import UserRepository
from services.auth_service import AuthService
from utils.database import SessionLocal
from utils.message import Message
from utils.validators import Validators

logger = logging.getLogger(__name__)


class ProfileHandler:
    """تغییر رمز عبور از بخش تنظیمات."""

    PASSWORD_OLD, PASSWORD_NEW = range(2)

    @staticmethod
    async def delete_message(update: Update):
        """پیام حاوی رمز از چت پاک می‌شود."""

        try:
            await update.message.delete()
        except Exception:
            pass

    # ---------- تغییر رمز عبور ----------

    async def password_start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if await require_login(update) is None:
            return ConversationHandler.END

        await update.message.reply_text(
            "رمز عبور فعلی را وارد کن:", reply_markup=MainMenu.cancel_menu)
        return self.PASSWORD_OLD

    async def get_old_password(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        password = update.message.text
        await self.delete_message(update)

        user = await require_login(update)
        if user is None:
            return ConversationHandler.END

        try:
            AuthService.check_password(user, password)
        except ValueError as error:
            await update.effective_message.reply_text(f"{error} دوباره وارد کن:")
            return self.PASSWORD_OLD

        await update.effective_message.reply_text("رمز عبور جدید را وارد کن:")
        return self.PASSWORD_NEW

    async def get_new_password(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        password = update.message.text
        await self.delete_message(update)

        if not Validators.validate_password(password):
            await update.effective_message.reply_text(
                "رمز عبور باید حداقل ۸ کاراکتر باشد. دوباره وارد کن:")
            return self.PASSWORD_NEW

        try:
            async with SessionLocal() as session, session.begin():
                user = await UserRepository(session).get_by_tel_id(str(update.effective_user.id))
                if user is None:
                    await update.effective_message.reply_text(
                        Message.LOGIN_REQUIRED, reply_markup=MainMenu.auth_menu)
                    return ConversationHandler.END

                await AuthService(session).change_password(user, password)

            await update.effective_message.reply_text(
                "رمز عبور با موفقیت تغییر کرد.", reply_markup=SettingsMenu.menu)

        except ValueError as error:
            await update.effective_message.reply_text(str(error), reply_markup=SettingsMenu.menu)

        except Exception:
            logger.exception("Change password error")
            await update.effective_message.reply_text(Message.ERROR, reply_markup=SettingsMenu.menu)

        return ConversationHandler.END

    async def cancel(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        await update.message.reply_text(Message.CANCELED, reply_markup=SettingsMenu.menu)
        return ConversationHandler.END

    def get_handlers(self):
        normal_text = filters.TEXT & ~filters.COMMAND & ~filters.Text([MainMenu.BTN_CANCEL])

        fallbacks = [
            CommandHandler("cancel", self.cancel),
            MessageHandler(filters.Text([MainMenu.BTN_CANCEL]), self.cancel),
        ]

        change_password = ConversationHandler(
            entry_points=[MessageHandler(
                filters.Text([SettingsMenu.BTN_CHANGE_PASSWORD]), self.password_start)],
            states={
                self.PASSWORD_OLD: [MessageHandler(normal_text, self.get_old_password)],
                self.PASSWORD_NEW: [MessageHandler(normal_text, self.get_new_password)],
            },
            fallbacks=fallbacks,
        )

        return [change_password]
