import logging
from telegram import Update
from telegram.ext import ContextTypes, ConversationHandler, MessageHandler, CommandHandler, filters

from interfaces.keyboards.admin import AdminMenu
from interfaces.keyboards.main_menu import MainMenu
from interfaces.session import require_admin
from services.admin_service import AdminService
from utils.database import SessionLocal
from utils.formatters import Formatters
from utils.message import Message

logger = logging.getLogger(__name__)


class AdminHandler:
    """پنل ادمین: آمار ربات، فهرست کاربران و اطلاعات یک کاربر."""

    USERNAME = 0

    async def admin_start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if await require_admin(update):
            await update.message.reply_text("پنل ادمین:", reply_markup=AdminMenu.menu)

    async def stats(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not await require_admin(update):
            return

        try:
            async with SessionLocal() as session:
                stats = await AdminService(session).get_stats()

            await update.message.reply_text(
                "📈 آمار ربات\n"
                f"تعداد کاربران: {stats['users']}\n"
                f"تعداد تراکنش‌ها: {stats['transactions']}\n"
                f"مجموع موجودی کاربران: {Formatters.money(stats['total_balance'])}",
                reply_markup=AdminMenu.menu)

        except Exception:
            logger.exception("Admin stats error")
            await update.message.reply_text("دریافت آمار با خطا مواجه شد.", reply_markup=AdminMenu.menu)

    async def users(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not await require_admin(update):
            return

        try:
            async with SessionLocal() as session:
                users = await AdminService(session).get_users()

            if not users:
                await update.message.reply_text("هنوز کاربری ثبت‌نام نکرده.", reply_markup=AdminMenu.menu)
                return

            lines = [f"👤 {user.username} | {Formatters.money(user.balance)}" for user in users]
            await update.message.reply_text(
                "آخرین کاربران:\n" + "\n".join(lines), reply_markup=AdminMenu.menu)

        except Exception:
            logger.exception("Admin users error")
            await update.message.reply_text("دریافت فهرست کاربران با خطا مواجه شد.", reply_markup=AdminMenu.menu)

    # ---------- اطلاعات کاربر ----------

    async def user_info_start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not await require_admin(update):
            return ConversationHandler.END
        await update.message.reply_text("نام‌کاربری را بنویس:", reply_markup=MainMenu.cancel_menu)
        return self.USERNAME

    async def get_username(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        try:
            async with SessionLocal() as session:
                user, transaction_count = await AdminService(session).get_user_info(update.message.text)

        except ValueError as error:
            await update.message.reply_text(f"{error}\nدوباره بنویس یا لغو را بزن.")
            return self.USERNAME

        except Exception:
            logger.exception("Admin user info error")
            await update.message.reply_text("دریافت اطلاعات کاربر با خطا مواجه شد.", reply_markup=AdminMenu.menu)
            return ConversationHandler.END

        await update.message.reply_text(
            "🔍 اطلاعات کاربر\n"
            f"نام: {user.first_name or '-'}\n"
            f"نام کاربری: {user.username}\n"
            f"آیدی تلگرام: {user.tel_id or 'خارج شده'}\n"
            f"موجودی: {Formatters.money(user.balance)}\n"
            f"تعداد تراکنش‌ها: {transaction_count}",
            reply_markup=AdminMenu.menu)
        return ConversationHandler.END

    async def cancel(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        await update.message.reply_text(Message.CANCELED, reply_markup=AdminMenu.menu)
        return ConversationHandler.END

    def get_handlers(self):
        normal_text = filters.TEXT & ~filters.COMMAND & ~filters.Text([MainMenu.BTN_CANCEL])

        user_info = ConversationHandler(
            entry_points=[MessageHandler(filters.Text([AdminMenu.BTN_USER_INFO]), self.user_info_start)],
            states={self.USERNAME: [MessageHandler(normal_text, self.get_username)]},
            fallbacks=[
                CommandHandler("cancel", self.cancel),
                MessageHandler(filters.Text([MainMenu.BTN_CANCEL]), self.cancel),
            ],
        )
        return [
            user_info,
            CommandHandler("admin", self.admin_start),
            MessageHandler(filters.Text([AdminMenu.BTN_STATS]), self.stats),
            MessageHandler(filters.Text([AdminMenu.BTN_USERS]), self.users),
        ]
