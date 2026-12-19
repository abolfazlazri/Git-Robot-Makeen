from telegram import Update
from telegram.ext import (
    ContextTypes, ConversationHandler, MessageHandler, CommandHandler, filters,
)
from interfaces.keyboards.main_menu import MainMenu
from interfaces.keyboards.transaction_menu import TransactionMenu
from utils.validators import Validators
from utils.database import SessionLocal
from repositories.implementations.user_repository import UserRepository
from services.account_service import AccountService


class TransactionHandler:
    """مدیریت فرایند ثبت درآمد و هزینه به‌صورت مکالمه چندمرحله‌ای."""

    AMOUNT, CATEGORY, DESCRIPTION = range(3)

    @staticmethod
    def clear_data(context):
        for key in ("transaction_kind", "transaction_amount", "transaction_category"):
            context.user_data.pop(key, None)

    async def transaction_start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if update.message.text == MainMenu.BTN_INCOME:
            context.user_data["transaction_kind"] = "income"
        else:
            context.user_data["transaction_kind"] = "expense"
        await update.message.reply_text("مبلغ را به تومان وارد کن:")
        return self.AMOUNT

    async def get_amount(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        value = Validators.convert_persian_digits(update.message.text.strip()).replace(",", "")
        if not Validators.validate_amount(value):
            await update.message.reply_text("مبلغ نامعتبر است؛ یک عدد مثبت وارد کن:")
            return self.AMOUNT
        context.user_data["transaction_amount"] = int(value)
        await update.message.reply_text(
            "دسته‌بندی را انتخاب کن:", reply_markup=TransactionMenu.categories
        )
        return self.CATEGORY

    async def get_category(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        context.user_data["transaction_category"] = update.message.text
        await update.message.reply_text("توضیحات را بنویس یا برای رد کردن - بفرست:")
        return self.DESCRIPTION

    async def get_description(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        kind = context.user_data.get("transaction_kind")
        amount = context.user_data.get("transaction_amount")
        category = context.user_data.get("transaction_category")
        text = update.message.text.strip()
        description = "" if text == "-" else text

        telegram_id = str(update.effective_user.id)

        try:
            async with SessionLocal() as session:
                async with session.begin():
                    user_repository = UserRepository(session)
                    user = await user_repository.get_by_tel_id(telegram_id)
                    if user is None:
                        await update.effective_message.reply_text(
                            "حساب کاربری پیدا نشد. ابتدا ثبت‌نام یا ورود کن.",
                            reply_markup=MainMenu.auth_menu,
                        )
                        self.clear_data(context)
                        return ConversationHandler.END

                    account_service = AccountService(session)
                    if kind == "income":
                        await account_service.deposit(
                            user, amount, category, is_shared=False
                        )
                    else:
                        await account_service.withdraw(
                            user, amount, category, is_shared=False
                        )

            kind_name = "درآمد" if kind == "income" else "هزینه"
            await update.effective_message.reply_text(
                "تراکنش با موفقیت ذخیره شد.\\n"
                f"نوع: {kind_name}\\n"
                f"مبلغ: {amount:,} تومان\\n"
                f"دسته: {category}\\n"
                f"توضیحات: {description or 'ندارد'}",
                reply_markup=MainMenu.main_menu,
            )
        except Exception as error:
            print("Transaction service error:", error)
            await update.effective_message.reply_text(
                "ذخیره تراکنش انجام نشد. اتصال پایگاه داده و سرویس را بررسی کن.",
                reply_markup=MainMenu.main_menu,
            )

        self.clear_data(context)
        return ConversationHandler.END

    async def cancel_transaction(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        self.clear_data(context)
        await update.message.reply_text(
            "ثبت تراکنش لغو شد.", reply_markup=MainMenu.main_menu
        )
        return ConversationHandler.END

    def get_handler(self):
        normal_text = filters.TEXT & ~filters.COMMAND & ~filters.Text([MainMenu.BTN_CANCEL])
        return ConversationHandler(
            entry_points=[MessageHandler(
                filters.Text([MainMenu.BTN_INCOME, MainMenu.BTN_EXPENSE]),
                self.transaction_start,
            )],
            states={
                self.AMOUNT: [MessageHandler(normal_text, self.get_amount)],
                self.CATEGORY: [MessageHandler(normal_text, self.get_category)],
                self.DESCRIPTION: [MessageHandler(normal_text, self.get_description)],
            },
            fallbacks=[
                CommandHandler("cancel", self.cancel_transaction),
                MessageHandler(filters.Text([MainMenu.BTN_CANCEL]), self.cancel_transaction),
            ],
        )
