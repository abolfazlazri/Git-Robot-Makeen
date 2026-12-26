import asyncio
import logging
from datetime import datetime, time
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ContextTypes, ConversationHandler, MessageHandler, CommandHandler, filters

from interfaces.keyboards.main_menu import MainMenu
from interfaces.session import require_login
from repositories.implementations.user_repository import UserRepository
from services.account_service import AccountService
from utils.charts import Charts
from utils.database import SessionLocal
from utils.date_utils import DateUtils
from utils.formatters import Formatters
from utils.message import Message
from utils.validators import Validators

logger = logging.getLogger(__name__)


class ReportHandler:
    """گزارش مالی (به تفکیک دسته‌بندی) و تاریخچه‌ی تراکنش‌ها."""

    BTN_TODAY = "امروز"
    BTN_WEEK = "این هفته"
    BTN_MONTH = "این ماه"
    BTN_CUSTOM = "بازه دلخواه"
    REPORT_MENU = ReplyKeyboardMarkup(
        [[BTN_TODAY, BTN_WEEK], [BTN_MONTH, BTN_CUSTOM], [MainMenu.BTN_BACK]],
        resize_keyboard=True,
    )

    START_DATE, END_DATE = range(2)

    async def report_start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if await require_login(update) is None:
            return
        await update.message.reply_text("بازه‌ی گزارش را انتخاب کن:", reply_markup=self.REPORT_MENU)

    async def report_choice(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        choice = update.message.text

        if choice == self.BTN_TODAY:
            start_date = DateUtils.start_of_today()
        elif choice == self.BTN_WEEK:
            start_date = DateUtils.start_of_week()
        else:
            start_date = DateUtils.start_of_month()

        await self.send_report(update, choice, start_date, DateUtils.now())

    async def send_report(self, update: Update, title, start_date, end_date):
        """گزارش یک بازه را (کل + به تفکیک دسته‌بندی) می‌سازد و می‌فرستد."""

        try:
            async with SessionLocal() as session:
                user = await UserRepository(session).get_by_tel_id(str(update.effective_user.id))
                if user is None:
                    await update.message.reply_text(Message.LOGIN_REQUIRED, reply_markup=MainMenu.auth_menu)
                    return
                report = await AccountService(session).get_report(user, start_date, end_date)

            await update.message.reply_text(
                Formatters.report(title, report, user.balance), reply_markup=self.REPORT_MENU)

        except Exception:
            logger.exception("Report service error")
            await update.message.reply_text("دریافت گزارش با خطا مواجه شد.", reply_markup=self.REPORT_MENU)

    # ---------- بازه‌ی دلخواه ----------

    async def custom_start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if await require_login(update) is None:
            return ConversationHandler.END
        await update.message.reply_text(
            "تاریخ شروع را وارد کن (میلادی، مثلاً 2026-12-01):", reply_markup=MainMenu.cancel_menu)
        return self.START_DATE

    async def get_start_date(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        start = Validators.parse_date(update.message.text)

        if start is None:
            await update.message.reply_text("تاریخ نامعتبر است؛ مثل 2026-12-01 بنویس:")
            return self.START_DATE

        context.user_data["report_start"] = start
        await update.message.reply_text("تاریخ پایان را وارد کن (مثلاً 2026-12-19):")
        return self.END_DATE

    async def get_end_date(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        end = Validators.parse_date(update.message.text)

        if end is None:
            await update.message.reply_text("تاریخ نامعتبر است؛ مثل 2026-12-19 بنویس:")
            return self.END_DATE

        start = context.user_data.get("report_start")
        if start is None or end < start:
            await update.message.reply_text("تاریخ پایان نباید قبل از تاریخ شروع باشد؛ دوباره بنویس:")
            return self.END_DATE

        # از ابتدای روز شروع تا انتهای روز پایان
        await self.send_report(
            update, f"{start} تا {end}",
            datetime.combine(start, time.min), datetime.combine(end, time.max))

        context.user_data.pop("report_start", None)
        return ConversationHandler.END

    async def custom_cancel(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        context.user_data.pop("report_start", None)
        await update.message.reply_text(Message.CANCELED, reply_markup=self.REPORT_MENU)
        return ConversationHandler.END

    # ---------- تاریخچه ----------

    async def history(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        try:
            async with SessionLocal() as session:
                user = await UserRepository(session).get_by_tel_id(str(update.effective_user.id))
                if user is None:
                    await update.message.reply_text(Message.LOGIN_REQUIRED, reply_markup=MainMenu.auth_menu)
                    return
                account_service = AccountService(session)
                transactions = await account_service.show_all_transactions(user)

                if transactions:
                    # گزارش همه‌ی تراکنش‌ها (از اولین تراکنش تا الان) برای نمودار
                    report = await account_service.get_report(
                        user, transactions[0].created_at, DateUtils.now())

            if not transactions:
                await update.message.reply_text("هنوز تراکنشی ثبت نشده.")
                return

            lines = [Formatters.transaction_line(item) for item in transactions[-10:]]
            await update.message.reply_text("آخرین تراکنش‌ها:\n" + "\n".join(lines))

        except Exception:
            logger.exception("History service error")
            await update.message.reply_text("دریافت تاریخچه با خطا مواجه شد.")
            return

        await self.send_chart(update, report)

    async def send_chart(self, update: Update, report: dict):
        """نمودار درصد هر دسته را به صورت تصویر می‌فرستد."""

        try:
            # ساخت تصویر کمی طول می‌کشد؛ در thread جدا اجرا می‌شود تا ربات برای بقیه معطل نماند.
            image = await asyncio.to_thread(Charts.category_pie, report)

            if image is not None:
                await update.message.reply_photo(
                    image, caption="📊 درصد هر دسته از کل تراکنش‌ها")

        except Exception:
            logger.exception("Chart error")
            await update.message.reply_text("ساخت نمودار با خطا مواجه شد.")

    def get_handlers(self):
        normal_text = filters.TEXT & ~filters.COMMAND & ~filters.Text([MainMenu.BTN_CANCEL])

        custom_report = ConversationHandler(
            entry_points=[MessageHandler(filters.Text([self.BTN_CUSTOM]), self.custom_start)],
            states={
                self.START_DATE: [MessageHandler(normal_text, self.get_start_date)],
                self.END_DATE: [MessageHandler(normal_text, self.get_end_date)],
            },
            fallbacks=[
                CommandHandler("cancel", self.custom_cancel),
                MessageHandler(filters.Text([MainMenu.BTN_CANCEL]), self.custom_cancel),
            ],
        )
        return [
            custom_report,
            MessageHandler(filters.Text([MainMenu.BTN_REPORT]), self.report_start),
            MessageHandler(filters.Text([self.BTN_TODAY, self.BTN_WEEK, self.BTN_MONTH]), self.report_choice),
            MessageHandler(filters.Text([MainMenu.BTN_HISTORY]), self.history),
        ]
