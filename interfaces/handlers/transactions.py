from telegram import Update
from telegram.ext import (
    ContextTypes, ConversationHandler, MessageHandler, CommandHandler, filters,
)
from interfaces.keyboards.main_menu import MainMenu
from interfaces.session import main_keyboard, require_login
from interfaces.keyboards.transaction_menu import TransactionMenu
from utils.validators import Validators
from utils.database import SessionLocal
from repositories.implementations.user_repository import UserRepository
from services.account_service import AccountService


class TransactionHandler:
    """مدیریت فرایند ثبت درآمد و هزینه به‌صورت مکالمه چندمرحله‌ای."""

    AMOUNT, CATEGORY, DESCRIPTION = range(3)
    MAX_AMOUNT = 1_000_000_000

    @staticmethod
    def clear_data(context):
        for key in ("transaction_kind", "transaction_amount", "transaction_category"):
            context.user_data.pop(key, None)

    async def transaction_start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = await require_login(update)
        if user is None:
            return ConversationHandler.END

        if update.message.text == MainMenu.BTN_INCOME:
            context.user_data["transaction_kind"] = "income"
        else:
            context.user_data["transaction_kind"] = "expense"
        await update.message.reply_text(
            f"موجودی فعلی: {user.balance:,} تومان\nمبلغ را به تومان وارد کن:",
            reply_markup=MainMenu.cancel_menu,
        )
        return self.AMOUNT

    async def get_amount(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        amount = Validators.parse_amount(update.message.text)
        if amount is None:
            await update.message.reply_text(
                "مبلغ نامعتبر است؛ یک عدد صحیح مثبت (حداکثر یک میلیارد) وارد کن:"
            )
            return self.AMOUNT

        is_income = context.user_data.get("transaction_kind") == "income"
        if not is_income:
            user = await require_login(update)
            if user is None:
                return ConversationHandler.END
            if amount > user.balance:
                await update.message.reply_text(
                    f"موجودی کافی نیست. موجودی فعلی: {user.balance:,} تومان\n"
                    "مبلغ کمتری وارد کن یا لغو را بزن."
                )
                return self.AMOUNT

        context.user_data["transaction_amount"] = amount
        await update.message.reply_text(
            "دسته‌بندی را انتخاب کن:", reply_markup=self.categories(context)
        )
        return self.CATEGORY

    @staticmethod
    def categories(context):
        if context.user_data.get("transaction_kind") == "income":
            return TransactionMenu.income_categories
        return TransactionMenu.expense_categories

    async def get_category(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        keyboard = self.categories(context)
        allowed = {button.text for row in keyboard.keyboard for button in row}
        if update.message.text not in allowed:
            await update.message.reply_text(
                "یکی از دسته‌های روی صفحه‌کلید را انتخاب کن:", reply_markup=keyboard
            )
            return self.CATEGORY
        context.user_data["transaction_category"] = update.message.text
        await update.message.reply_text(
            "توضیحات را بنویس یا برای رد کردن - بفرست:",
            reply_markup=MainMenu.cancel_menu,
        )
        return self.DESCRIPTION

    async def get_description(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        kind = context.user_data.get("transaction_kind")
        amount = context.user_data.get("transaction_amount")
        category = context.user_data.get("transaction_category")
        text = update.message.text.strip()
        description = "" if text == "-" else text

        if description and not Validators.validate_text(description):
            await update.message.reply_text("توضیحات حداکثر ۲۵۰ کاراکتر باشد؛ دوباره بنویس:")
            return self.DESCRIPTION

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
                            user, amount, category, is_shared=False, description=description
                        )
                    else:
                        await account_service.withdraw(
                            user, amount, category, is_shared=False, description=description
                        )

            kind_name = "درآمد" if kind == "income" else "هزینه"
            await update.effective_message.reply_text(
                "تراکنش با موفقیت ذخیره شد.\n"
                f"نوع: {kind_name}\n"
                f"مبلغ: {amount:,} تومان\n"
                f"دسته: {category}\n"
                f"توضیحات: {description or 'ندارد'}\n"
                f"موجودی: {user.balance:,} تومان",
                reply_markup=main_keyboard(update.effective_user.id),
            )
        except ValueError as error:
            await update.effective_message.reply_text(
                str(error), reply_markup=main_keyboard(update.effective_user.id)
            )
        except Exception as error:
            print("Transaction service error:", error)
            await update.effective_message.reply_text(
                "ذخیره تراکنش انجام نشد. اتصال پایگاه داده و سرویس را بررسی کن.",
                reply_markup=main_keyboard(update.effective_user.id),
            )

        self.clear_data(context)
        return ConversationHandler.END

    async def cancel_transaction(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        self.clear_data(context)
        await update.message.reply_text(
            "ثبت تراکنش لغو شد.", reply_markup=main_keyboard(update.effective_user.id)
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
