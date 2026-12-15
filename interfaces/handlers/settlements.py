from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ContextTypes, MessageHandler, filters
from interfaces.keyboards.main_menu import MainMenu


class SettlementHandler:
    """مدیریت منو و درخواست‌های مربوط به تسویه حساب."""

    BTN_PAY = "💳 اعلام پرداخت"
    BTN_PENDING = "⏳ پرداخت‌های در انتظار تأیید"
    SETTLEMENT_MENU = ReplyKeyboardMarkup(
        [[BTN_PAY], [BTN_PENDING], [MainMenu.BTN_BACK]], resize_keyboard=True
    )

    async def settlement_start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        await update.message.reply_text(
            "بخش تسویه حساب:", reply_markup=self.SETTLEMENT_MENU
        )

    async def settlement_action(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        action = update.message.text
        # TODO: اتصال اعلام پرداخت، تأیید پرداخت و نمایش بدهی‌ها به services.
        await update.message.reply_text(
            f"گزینه «{action}» هنوز به سرویس تسویه متصل نشده.",
            reply_markup=self.SETTLEMENT_MENU,
        )

    def get_handlers(self):
        return [
            MessageHandler(filters.Text([MainMenu.BTN_SETTLEMENT]), self.settlement_start),
            MessageHandler(filters.Text([self.BTN_PAY, self.BTN_PENDING]), self.settlement_action),
        ]
