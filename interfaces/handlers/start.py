from telegram import Update
from telegram.ext import CommandHandler, MessageHandler, ContextTypes, filters
from interfaces.keyboards.main_menu import MainMenu
from interfaces.session import require_login
from services.auth_service import AuthService
from utils.database import SessionLocal
from utils.formatters import Formatters


class StartHandler:
    """دستور شروع، منوی اصلی، حساب کاربری، تنظیمات و خروج."""

    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if await require_login(update):
            await update.message.reply_text(
<<<<<<< HEAD
                "سلام! به ربات مدیریت مالی خوش آمدی.", reply_markup=MainMenu.main_menu)
=======
'''سلام!
به ربات مدیریت مالی خوش آمدی.''',
                reply_markup=main_keyboard(update.effective_user.id),
            )
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f

    async def show_main_menu(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if await require_login(update):
            await update.message.reply_text("منوی اصلی:", reply_markup=MainMenu.main_menu)

    async def account(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = await require_login(update)
        if user is None:
            return

        await update.message.reply_text(
            "👤 حساب کاربری\n"
            f"نام: {user.first_name or '-'}\n"
            f"نام کاربری: {user.username}\n"
            f"موجودی: {Formatters.money(user.balance)}"
        )

    async def settings(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        # TODO: تغییر رمز عبور و ویرایش نام.
        await update.message.reply_text("تنظیمات هنوز آماده نیست.")

    async def logout(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        async with SessionLocal() as session, session.begin():
            await AuthService(session).logout(str(update.effective_user.id))

        context.user_data.clear()
        await update.message.reply_text("از حساب خارج شدی.", reply_markup=MainMenu.auth_menu)

    def get_handlers(self):
        return [
            CommandHandler("start", self.start),
            MessageHandler(filters.Text([MainMenu.BTN_BACK]), self.show_main_menu),
            MessageHandler(filters.Text([MainMenu.BTN_ACCOUNT]), self.account),
            MessageHandler(filters.Text([MainMenu.BTN_SETTINGS]), self.settings),
            MessageHandler(filters.Text([MainMenu.BTN_LOGOUT]), self.logout),
        ]
