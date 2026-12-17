from telegram import Update
from telegram.ext import CommandHandler, MessageHandler, ContextTypes, filters
from interfaces.keyboards.main_menu import MainMenu
from interfaces.session import main_keyboard, require_login
from repositories.implementations.user_repository import UserRepository
from utils.database import SessionLocal


class StartHandler:
    """مدیریت دستور شروع، منوی اصلی، حساب کاربری و تنظیمات."""

    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if await require_login(update):
            await update.message.reply_text(
                "سلام! به ربات مدیریت مالی خوش آمدی.",
                reply_markup=main_keyboard(update.effective_user.id),
            )

    async def show_main_menu(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if await require_login(update):
            await update.message.reply_text(
                "منوی اصلی:", reply_markup=main_keyboard(update.effective_user.id)
            )

    async def account(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = await require_login(update)
        if user is None:
            return
        await update.message.reply_text(
            "👤 حساب کاربری\n"
            f"نام: {user.first_name or '-'}\n"
            f"نام کاربری: {user.username}\n"
            f"موجودی: {user.balance:,} تومان"
        )
        # TODO: تغییر رمز عبور و ویرایش نام.

    async def logout(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        async with SessionLocal() as session, session.begin():
            await UserRepository(session).unlink_tel_id(str(update.effective_user.id))
        context.user_data.clear()
        await update.message.reply_text(
            "از حساب خارج شدی.", reply_markup=MainMenu.auth_menu
        )

    async def settings(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        # TODO: پیاده‌سازی تنظیمات کاربر (مثلاً اعلان‌ها).
        await update.message.reply_text("تنظیمات هنوز آماده نیست.")

    def get_handlers(self):
        return [
            CommandHandler("start", self.start),
            MessageHandler(filters.Text([MainMenu.BTN_BACK]), self.show_main_menu),
            MessageHandler(filters.Text([MainMenu.BTN_ACCOUNT]), self.account),
            MessageHandler(filters.Text([MainMenu.BTN_SETTINGS]), self.settings),
            MessageHandler(filters.Text([MainMenu.BTN_LOGOUT]), self.logout),
        ]
