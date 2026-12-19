import os

from telegram import Update
from telegram.ext import CommandHandler, ContextTypes, MessageHandler, filters

from interfaces.keyboards.admin_menu import AdminMenu
from interfaces.keyboards.main_menu import MainMenu


class AdminHandler:
    """ورود محافظت‌شده به پنل مدیریت."""

    @staticmethod
    def is_admin(telegram_id):
        admin_ids = {
            value.strip()
            for value in os.getenv("ADMIN_TELEGRAM_IDS", "").split(",")
            if value.strip()
        }
        return str(telegram_id) in admin_ids

    async def admin_start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.effective_user
        if user is None or not self.is_admin(user.id):
            await update.effective_message.reply_text("شما دسترسی ادمین ندارید.")
            return

        # TODO: عملیات مدیریتی (فهرست کاربران، گزارش کلی).
        await update.effective_message.reply_text(
            "به پنل مدیریت خوش آمدید.\n"
            "در این نسخه فقط ورودی پنل اضافه شده و عملیات مدیریتی هنوز سرویس ندارد.",
            reply_markup=AdminMenu.menu,
        )

    async def admin_back(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.effective_user
        if user is None or not self.is_admin(user.id):
            await update.effective_message.reply_text("شما دسترسی ادمین ندارید.")
            return
        await update.effective_message.reply_text(
            "بازگشت به پنل مدیریت.", reply_markup=AdminMenu.menu
        )

    def get_handlers(self):
        return [
            CommandHandler("admin", self.admin_start),
            MessageHandler(filters.Text([MainMenu.BTN_ADMIN]), self.admin_start),
            MessageHandler(filters.Text([AdminMenu.BTN_BACK]), self.admin_back),
        ]
