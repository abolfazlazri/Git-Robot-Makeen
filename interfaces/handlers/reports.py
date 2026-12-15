from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ContextTypes, MessageHandler, filters
from interfaces.keyboards.main_menu import MainMenu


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
        await update.message.reply_text("نوع گزارش را انتخاب کن:", reply_markup=self.REPORT_MENU)

    async def report_choice(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        choice = update.message.text
        # TODO: انتخاب بازه و دریافت گزارش از سرویس گزارش‌گیری.
        # TODO: خروجی سرویس را با utils.formatters قالب‌بندی کن.
        await update.message.reply_text(
            f"گزارش «{choice}» هنوز به سرویس و دیتابیس متصل نشده.",
            reply_markup=self.REPORT_MENU,
        )

    async def history(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        # TODO: خواندن تاریخچه تراکنش‌ها از سرویس
        await update.message.reply_text("تاریخچهٔ تراکنش‌ها هنوز به سرویس متصل نشده.")

    def get_handlers(self):
        return [
            MessageHandler(filters.Text([MainMenu.BTN_REPORT]), self.report_start),
            MessageHandler(filters.Text([
                self.BTN_TODAY, self.BTN_WEEK, self.BTN_MONTH, self.BTN_CUSTOM,
            ]), self.report_choice),
            MessageHandler(filters.Text([MainMenu.BTN_HISTORY]), self.history),
        ]
