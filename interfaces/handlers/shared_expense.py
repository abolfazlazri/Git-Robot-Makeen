from telegram import Update
from telegram.ext import ContextTypes, ConversationHandler, MessageHandler, CommandHandler, filters

from interfaces.keyboards.groups import GroupMenu
from interfaces.keyboards.main_menu import MainMenu
from interfaces.keyboards.transactions import TransactionMenu
from interfaces.session import require_login
from repositories.implementations.user_repository import UserRepository
from services.split_service import SplitService
from utils.database import SessionLocal
from utils.formatters import Formatters
from utils.message import Message
from utils.validators import Validators


class SharedExpenseHandler:
    """ثبت هزینه‌ی مشترک (دنگ): مبلغ کل، دسته‌بندی و سهم دیگران."""

    AMOUNT, CATEGORY, SHARES = range(3)

    @staticmethod
    def clear_data(context):
        context.user_data.pop("shared_amount", None)
        context.user_data.pop("shared_category", None)

    @staticmethod
    def parse_shares(text):
        """هر خط «نام‌کاربری مبلغ» است؛ خروجی {نام‌کاربری: مبلغ}."""

        shares = {}
        for line in text.strip().splitlines():
            parts = line.split()
            if len(parts) != 2:
                raise ValueError("هر خط باید به شکل «نام‌کاربری مبلغ» باشد.")

            username, amount = parts[0].lower(), Validators.parse_amount(parts[1])
            if amount is None or username in shares:
                raise ValueError(f"مبلغ نامعتبر یا نام تکراری: {username}")
            shares[username] = amount
        return shares

    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if await require_login(update) is None:
            return ConversationHandler.END
        await update.message.reply_text(
            "مبلغ کل هزینه‌ای که پرداخت کردی را وارد کن:", reply_markup=MainMenu.cancel_menu)
        return self.AMOUNT

    async def get_amount(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = await require_login(update)
        if user is None:
            return ConversationHandler.END

        amount = Validators.parse_amount(update.message.text)
        if amount is None:
            await update.message.reply_text("مبلغ نامعتبر است؛ دوباره وارد کن:")
            return self.AMOUNT

        if amount > user.balance:
            await update.message.reply_text(
                f"موجودی کافی نیست. موجودی فعلی: {Formatters.money(user.balance)}")
            return self.AMOUNT

        context.user_data["shared_amount"] = amount
        await update.message.reply_text(
            "دسته‌بندی را انتخاب کن:", reply_markup=TransactionMenu.expense_categories)
        return self.CATEGORY

    async def get_category(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if update.message.text not in TransactionMenu.expense_list:
            await update.message.reply_text(
                "یکی از دسته‌ها را انتخاب کن:", reply_markup=TransactionMenu.expense_categories)
            return self.CATEGORY

        context.user_data["shared_category"] = update.message.text
        await update.message.reply_text(
            "سهم بقیه را بنویس؛ هر نفر در یک خط به شکل «نام‌کاربری مبلغ»:\n"
            "sara 50000\n"
            "reza 30000\n\n"
            "باقی‌مانده سهم خودت حساب می‌شود.",
            reply_markup=MainMenu.cancel_menu)
        return self.SHARES

    async def get_shares(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        total = context.user_data["shared_amount"]
        category = context.user_data["shared_category"]

        try:
            shares = self.parse_shares(update.message.text)

            async with SessionLocal() as session, session.begin():
                user = await UserRepository(session).get_by_tel_id(str(update.effective_user.id))
                if user is None:
                    await update.message.reply_text(Message.LOGIN_REQUIRED, reply_markup=MainMenu.auth_menu)
                    return ConversationHandler.END
                debtors, own_share = await SplitService(session).create_shared_expense(
                    user, total, category, shares)

        except ValueError as error:
            await update.message.reply_text(f"{error}\nدوباره بنویس یا لغو را بزن.")
            return self.SHARES

        self.clear_data(context)
        await update.message.reply_text(
            "هزینه‌ی مشترک ثبت شد.\n"
            f"مبلغ کل: {Formatters.money(total)}\n"
            f"سهم خودت: {Formatters.money(own_share)}\n"
            f"موجودی: {Formatters.money(user.balance)}\n\n"
            "بدهکارها از بخش «🤝 تسویه حساب» سهم خود را پرداخت می‌کنند.",
            reply_markup=GroupMenu.menu)
        return ConversationHandler.END

    async def cancel(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        self.clear_data(context)
        await update.message.reply_text(Message.CANCELED, reply_markup=GroupMenu.menu)
        return ConversationHandler.END

    def get_handler(self):
        normal_text = filters.TEXT & ~filters.COMMAND & ~filters.Text([MainMenu.BTN_CANCEL])

        return ConversationHandler(
            entry_points=[MessageHandler(filters.Text([GroupMenu.BTN_SHARED_EXPENSE]), self.start)],
            states={
                self.AMOUNT: [MessageHandler(normal_text, self.get_amount)],
                self.CATEGORY: [MessageHandler(normal_text, self.get_category)],
                self.SHARES: [MessageHandler(normal_text, self.get_shares)],
            },
            fallbacks=[
                CommandHandler("cancel", self.cancel),
                MessageHandler(filters.Text([MainMenu.BTN_CANCEL]), self.cancel),
            ],
        )
