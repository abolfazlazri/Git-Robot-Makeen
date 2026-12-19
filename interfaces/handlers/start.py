from telegram import Update
from telegram.ext import CommandHandler, MessageHandler, ContextTypes, filters
from interfaces.keyboards.main_menu import MainMenu
from interfaces.handlers.admin import AdminHandler


class StartHandler:
    """مدیریت دستور شروع، منوی اصلی، حساب کاربری و تنظیمات."""

    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if context.user_data.get("is_logged_in"):
            keyboard = (
                MainMenu.admin_main_menu
                if AdminHandler.is_admin(update.effective_user.id)
                else MainMenu.main_menu
            )
            await update.message.reply_text(
                "سلام! به ربات مدیریت مالی خوش آمدی.", reply_markup=keyboard
            )
        else:
            await update.message.reply_text(
                "سلام! 👋\nبه ربات مدیریت مالی خوش آمدی.\nابتدا ثبت‌نام کن یا وارد حساب شو.",
                reply_markup=MainMenu.auth_menu,
            )

    async def show_main_menu(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        await update.message.reply_text("منوی اصلی:", reply_markup=MainMenu.main_menu)

    async def account(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        # TODO: اتصال به سرویس پروفایل
        await update.message.reply_text("TODO: اتصال بخش حساب کاربری به سرویس پروفایل.")

    async def settings(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        # TODO: پیاده‌سازی تنظیمات کاربر
        await update.message.reply_text("TODO: پیاده‌سازی تنظیمات کاربر.")

    def get_handlers(self):
        return [
            CommandHandler("start", self.start),
            MessageHandler(filters.Text([MainMenu.BTN_BACK]), self.show_main_menu),
            MessageHandler(filters.Text([MainMenu.BTN_ACCOUNT]), self.account),
            MessageHandler(filters.Text([MainMenu.BTN_SETTINGS]), self.settings),
        ]
