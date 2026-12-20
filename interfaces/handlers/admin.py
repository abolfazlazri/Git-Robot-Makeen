import os

from telegram import Update
from telegram.ext import CommandHandler, ContextTypes, MessageHandler, filters

from interfaces.keyboards.admin_menu import AdminMenu
from interfaces.keyboards.main_menu import MainMenu
from services.admin_service import AdminService
from utils.database import SessionLocal


class AdminHandler:
    """ورود محافظت‌شده به پنل مدیریت و گزارش‌های مدیر."""

    MAX_USERS_SHOWN = 50

    @staticmethod
    def is_admin(telegram_id):
        admin_ids = {
            value.strip()
            for value in os.getenv("ADMIN_TELEGRAM_IDS", "").split(",")
            if value.strip()
        }
        return str(telegram_id) in admin_ids

    async def check_admin(self, update: Update) -> bool:
        user = update.effective_user
        if user is None or not self.is_admin(user.id):
            await update.effective_message.reply_text("شما دسترسی ادمین ندارید.")
            return False
        return True

    async def admin_start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not await self.check_admin(update):
            return
        await update.effective_message.reply_text(
            "به پنل مدیریت خوش آمدید.", reply_markup=AdminMenu.menu,
        )

    async def admin_back(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not await self.check_admin(update):
            return
        await update.effective_message.reply_text(
            "بازگشت به پنل مدیریت.", reply_markup=AdminMenu.menu
        )

    async def list_users(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not await self.check_admin(update):
            return

        async with SessionLocal() as session:
            users = await AdminService(session).list_users()

        lines = [
            f"{user.username} | {user.balance:,} تومان | "
            f"{'متصل' if user.tel_id else 'خارج‌شده'}"
            for user in users[:self.MAX_USERS_SHOWN]
        ]
        text = f"تعداد کاربران: {len(users)}\n" + "\n".join(lines)
        if len(users) > self.MAX_USERS_SHOWN:
            text += f"\n... و {len(users) - self.MAX_USERS_SHOWN} کاربر دیگر"
        await update.effective_message.reply_text(text, reply_markup=AdminMenu.menu)

    async def summary(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not await self.check_admin(update):
            return

        async with SessionLocal() as session:
            data = await AdminService(session).get_summary()

        await update.effective_message.reply_text(
            "📈 گزارش کلی:\n"
            f"کاربران: {data['users']} (متصل: {data['linked_users']})\n"
            f"مجموع موجودی کاربران: {data['total_balance']:,} تومان\n"
            f"تعداد تراکنش‌ها: {data['transactions']}\n"
            f"مجموع واریز: {data['deposits']:,} تومان\n"
            f"مجموع برداشت: {data['withdraws']:,} تومان\n"
            f"بدهی‌های پرداخت‌نشده: {data['pending_debts']} "
            f"({data['pending_amount']:,} تومان)",
            reply_markup=AdminMenu.menu,
        )

    def get_handlers(self):
        return [
            CommandHandler("admin", self.admin_start),
            MessageHandler(filters.Text([MainMenu.BTN_ADMIN]), self.admin_start),
            MessageHandler(filters.Text([AdminMenu.BTN_BACK]), self.admin_back),
            MessageHandler(filters.Text([AdminMenu.BTN_USERS]), self.list_users),
            MessageHandler(filters.Text([AdminMenu.BTN_SUMMARY]), self.summary),
        ]
