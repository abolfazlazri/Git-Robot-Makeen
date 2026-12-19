from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ContextTypes, MessageHandler, filters
from datetime import datetime, timedelta
from utils.database import SessionLocal
from repositories.implementations.user_repository import UserRepository
from services.account_service import AccountService
from enums.transaction_type import TransactionType
from interfaces.keyboards.main_menu import MainMenu
from interfaces.session import require_login


class ReportHandler:
    """مدیریت انتخاب نوع گزارش و مشاهده تاریخچه تراکنش‌ها."""

    BTN_TODAY = "امروز"
    BTN_WEEK = "این هفته"
    BTN_MONTH = "این ماه"
    BTN_CUSTOM = "بازه دلخواه"
    REPORT_MENU = ReplyKeyboardMarkup(
        [[BTN_TODAY, BTN_WEEK], [BTN_MONTH, BTN_CUSTOM], [MainMenu.BTN_BACK]],
        resize_keyboard=True,
    )

    async def report_start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if await require_login(update) is None:
            return
        await update.message.reply_text("نوع گزارش را انتخاب کن:", reply_markup=self.REPORT_MENU)

    async def report_choice(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        choice = update.message.text
        if choice == self.BTN_CUSTOM:
            # TODO: دریافت تاریخ شروع و پایان و ساخت گزارش همان بازه.
            await update.effective_message.reply_text(
                "گزارش بازه دلخواه هنوز در اینترفیس پیاده‌سازی نشده.",
                reply_markup=self.REPORT_MENU,
            )
            return

        now = datetime.now()
        if choice == self.BTN_TODAY:
            start_date = now.replace(hour=0, minute=0, second=0, microsecond=0)
        elif choice == self.BTN_WEEK:
            start_date = (now - timedelta(days=now.weekday())).replace(
                hour=0, minute=0, second=0, microsecond=0
            )
        else:
            start_date = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)

        try:
            async with SessionLocal() as session:
                user_repository = UserRepository(session)
                user = await user_repository.get_by_tel_id(str(update.effective_user.id))
                if user is None:
                    await update.effective_message.reply_text(
                        "حساب کاربری پیدا نشد.", reply_markup=MainMenu.auth_menu
                    )
                    return
                service = AccountService(session)
                transactions = await service.show_transactions_filter_by_date(
                    user, start_date, now
                )

            income = sum(
                item.amount for item in transactions
                if item.transaction_type == TransactionType.DEPOSIT.value
            )
            expense = sum(
                item.amount for item in transactions
                if item.transaction_type == TransactionType.WITHDRAW.value
            )
            await update.effective_message.reply_text(
                f"گزارش {choice}:\n"
                f"تعداد تراکنش‌ها: {len(transactions)}\n"
                f"مجموع درآمد: {income:,} تومان\n"
                f"مجموع هزینه: {expense:,} تومان\n"
                f"خالص: {income - expense:,} تومان\n"
                f"موجودی فعلی: {user.balance:,} تومان",
                reply_markup=self.REPORT_MENU,
            )
        except Exception as error:
            print("Report service error:", error)
            await update.effective_message.reply_text(
                "دریافت گزارش با خطا مواجه شد.", reply_markup=self.REPORT_MENU
            )

    async def history(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        try:
            async with SessionLocal() as session:
                user_repository = UserRepository(session)
                user = await user_repository.get_by_tel_id(str(update.effective_user.id))
                if user is None:
                    await update.effective_message.reply_text(
                        "حساب کاربری پیدا نشد.", reply_markup=MainMenu.auth_menu
                    )
                    return
                service = AccountService(session)
                transactions = await service.show_all_transactions(user)

            if not transactions:
                await update.effective_message.reply_text("هنوز تراکنشی ثبت نشده.")
                return

            lines = []
            for item in transactions[-10:]:
                lines.append(
                    f"{item.transaction_type} | {item.amount:,} تومان | "
                    f"{item.category_name} | {item.created_at:%Y-%m-%d}"
                )
            await update.effective_message.reply_text(
                "آخرین تراکنش‌ها:\n" + "\n".join(lines)
            )
        except Exception as error:
            print("History service error:", error)
            await update.effective_message.reply_text("دریافت تاریخچه با خطا مواجه شد.")

    def get_handlers(self):
        return [
            MessageHandler(filters.Text([MainMenu.BTN_REPORT]), self.report_start),
            MessageHandler(filters.Text([
                self.BTN_TODAY, self.BTN_WEEK, self.BTN_MONTH, self.BTN_CUSTOM,
            ]), self.report_choice),
            MessageHandler(filters.Text([MainMenu.BTN_HISTORY]), self.history),
        ]
