import logging
from telegram import Update
from telegram.ext import ContextTypes, ConversationHandler, CommandHandler, MessageHandler, filters

from interfaces.keyboards.main_menu import MainMenu
from services.auth_service import AuthService
from utils.database import SessionLocal
from utils.message import Message
from utils.validators import Validators

logger = logging.getLogger(__name__)


class ProfileHandler:
    """فراموشی رمز عبور: بررسی ایمیل و ثبت رمز جدید."""

    USERNAME, EMAIL, PASSWORD_NEW = range(3)

    @staticmethod
    async def delete_message(update: Update):
        """پیام حاوی ایمیل یا رمز از چت پاک می‌شود."""

        try:
            await update.message.delete()
        except Exception:
            pass

    @staticmethod
    def clear_data(context):
        context.user_data.pop("reset_username", None)
        context.user_data.pop("reset_email", None)

    # ---------- فراموشی رمز عبور ----------

    async def forgot_start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        await update.message.reply_text(
            "نام کاربری را وارد کن:", reply_markup=MainMenu.cancel_menu)
        return self.USERNAME

    async def get_username(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        username = update.message.text.strip()

        if not Validators.validate_username(username):
            await update.message.reply_text(
                "نام کاربری باید ۳ تا ۳۰ کاراکتر و شامل حروف انگلیسی، عدد یا _ باشد.")
            return self.USERNAME

        context.user_data["reset_username"] = username
        await update.message.reply_text("ایمیلی که با آن ثبت‌نام کردی را وارد کن:")
        return self.EMAIL

    async def get_email(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        email = update.message.text.strip()
        await self.delete_message(update)

        try:
            async with SessionLocal() as session:
                await AuthService(session).check_recovery_email(
                    context.user_data.get("reset_username"), email)

        except ValueError as error:
            self.clear_data(context)
            await update.effective_message.reply_text(str(error), reply_markup=MainMenu.auth_menu)
            return ConversationHandler.END

        context.user_data["reset_email"] = email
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
                await AuthService(session).reset_password(
                    context.user_data.get("reset_username"),
                    context.user_data.get("reset_email"),
                    password)

            await update.effective_message.reply_text(
                "رمز عبور با موفقیت تغییر کرد. حالا با رمز جدید وارد شو.",
                reply_markup=MainMenu.auth_menu)

        except ValueError as error:
            await update.effective_message.reply_text(str(error), reply_markup=MainMenu.auth_menu)

        except Exception:
            logger.exception("Reset password error")
            await update.effective_message.reply_text(Message.ERROR, reply_markup=MainMenu.auth_menu)

        self.clear_data(context)
        return ConversationHandler.END

    async def cancel(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        self.clear_data(context)
        await update.message.reply_text(Message.CANCELED, reply_markup=MainMenu.auth_menu)
        return ConversationHandler.END

    def get_handlers(self):
        normal_text = filters.TEXT & ~filters.COMMAND & ~filters.Text([MainMenu.BTN_CANCEL])

        fallbacks = [
            CommandHandler("cancel", self.cancel),
            MessageHandler(filters.Text([MainMenu.BTN_CANCEL]), self.cancel),
        ]

        forgot_password = ConversationHandler(
            entry_points=[MessageHandler(
                filters.Text([MainMenu.BTN_FORGOT_PASSWORD]), self.forgot_start)],
            states={
                self.USERNAME: [MessageHandler(normal_text, self.get_username)],
                self.EMAIL: [MessageHandler(normal_text, self.get_email)],
                self.PASSWORD_NEW: [MessageHandler(normal_text, self.get_new_password)],
            },
            fallbacks=fallbacks,
        )

        return [forgot_password]
