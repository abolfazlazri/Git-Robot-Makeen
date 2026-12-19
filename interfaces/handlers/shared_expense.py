from telegram import Update
from telegram.ext import (
    ContextTypes, ConversationHandler, MessageHandler, CommandHandler, filters,
)

from interfaces.keyboards.group_menu import GroupMenu
from interfaces.keyboards.main_menu import MainMenu
from interfaces.keyboards.transaction_menu import TransactionMenu
from interfaces.notifier import Notifier
from interfaces.session import require_login
from repositories.implementations.user_repository import UserRepository
from services.transaction_coordinator import TransactionCoordinator
from utils.database import SessionLocal
from utils.validators import Validators


class SharedExpenseHandler:
    """ثبت هزینه مشترک (دنگ): مبلغ کل، دسته‌بندی و سهم دیگران."""

    AMOUNT, CATEGORY, SHARES = range(3)

    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if await require_login(update) is None:
            return ConversationHandler.END
        await update.message.reply_text(
            "مبلغ کل هزینه‌ای که پرداخت کردی را وارد کن:",
            reply_markup=MainMenu.cancel_menu,
        )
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
                f"موجودی کافی نیست. موجودی فعلی: {user.balance:,} تومان"
            )
            return self.AMOUNT

        context.user_data["shared_amount"] = amount
        await update.message.reply_text(
            "دسته‌بندی را انتخاب کن:", reply_markup=TransactionMenu.expense_categories
        )
        return self.CATEGORY

    async def get_category(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        keyboard = TransactionMenu.expense_categories
        allowed = {button.text for row in keyboard.keyboard for button in row}
        if update.message.text not in allowed:
            await update.message.reply_text("یکی از دسته‌ها را انتخاب کن:")
            return self.CATEGORY

        context.user_data["shared_category"] = update.message.text
        await update.message.reply_text(
            "سهم بقیه را بنویس؛ هر نفر در یک خط به شکل «نام‌کاربری مبلغ»:\n"
            "sara 50000\n"
            "reza 30000\n\n"
            "باقی‌مانده سهم خودت حساب می‌شود.",
            reply_markup=MainMenu.cancel_menu,
        )
        return self.SHARES

    @staticmethod
    def parse_shares(text):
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

    async def get_shares(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        total = context.user_data["shared_amount"]
        category = context.user_data["shared_category"]

        notifications = []  # (tel_id بدهکار، سهم او) برای اطلاع‌رسانی بعد از ثبت

        try:
            shares = self.parse_shares(update.message.text)
            async with SessionLocal() as session, session.begin():
                user = await UserRepository(session).get_by_tel_id(
                    str(update.effective_user.id))
                if user is None:
                    raise ValueError("ابتدا وارد حساب شو.")

                others = {name: amount for name, amount in shares.items()
                          if name != user.username.lower()}
                own_share = total - sum(others.values())
                if not others:
                    raise ValueError("حداقل یک نفر غیر از خودت را وارد کن.")
                if own_share < 0:
                    raise ValueError("جمع سهم‌ها از مبلغ کل بیشتر است.")
                if user.username.lower() in shares and shares[user.username.lower()] != own_share:
                    raise ValueError("جمع سهم‌ها با مبلغ کل برابر نیست.")
                if own_share:
                    others[user.username.lower()] = own_share

                await TransactionCoordinator(session).create_transaction(
                    user, total, category, True, others)

                for name, amount in others.items():
                    debtor = await UserRepository(session).get_by_username(name)
                    if debtor.id != user.id:
                        notifications.append((debtor.tel_id, amount))
        except ValueError as error:
            await update.message.reply_text(f"{error}\nدوباره بنویس یا لغو را بزن.")
            return self.SHARES

        context.user_data.pop("shared_amount", None)
        context.user_data.pop("shared_category", None)

        # بعد از ثبت موفق، به بدهکارها خبر می‌دهیم.
        for tel_id, amount in notifications:
            await Notifier.send(
                context.bot, tel_id,
                f"{user.username} یک هزینه مشترک ({category}) ثبت کرد.\n"
                f"سهم تو: {amount:,} تومان\n"
                "برای پرداخت یا رد کردن، از «🤝 تسویه حساب» استفاده کن.",
            )

        await update.message.reply_text(
            f"هزینه مشترک ثبت شد.\nمبلغ کل: {total:,} تومان\n"
            f"سهم خودت: {own_share:,} تومان\nموجودی: {user.balance:,} تومان",
            reply_markup=GroupMenu.menu,
        )
        return ConversationHandler.END

    async def cancel(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        context.user_data.pop("shared_amount", None)
        context.user_data.pop("shared_category", None)
        await update.message.reply_text("لغو شد.", reply_markup=GroupMenu.menu)
        return ConversationHandler.END

    def get_handler(self):
        normal_text = filters.TEXT & ~filters.COMMAND & ~filters.Text([MainMenu.BTN_CANCEL])
        return ConversationHandler(
            entry_points=[MessageHandler(
                filters.Text([GroupMenu.BTN_SHARED_EXPENSE]), self.start)],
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
