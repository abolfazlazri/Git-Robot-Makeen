import logging
from telegram import Update
from telegram.ext import ContextTypes, ConversationHandler, MessageHandler, CommandHandler, filters

from interfaces.keyboards.main_menu import MainMenu
from interfaces.keyboards.transactions import TransactionMenu
from interfaces.session import require_login
from repositories.implementations.user_repository import UserRepository
from services.account_service import AccountService
from utils.database import SessionLocal
from utils.formatters import Formatters
from utils.message import Message
from utils.validators import Validators

logger = logging.getLogger(__name__)


class TransactionHandler:
    """ثبت درآمد و هزینه به صورت مکالمه‌ی چندمرحله‌ای."""

    AMOUNT, CATEGORY, DESCRIPTION = range(3)

    @staticmethod
    def clear_data(context):
        for key in ('transaction_kind', 'transaction_amount', 'transaction_category'):
            context.user_data.pop(key, None)

    @staticmethod
    def is_income(context):
        return context.user_data.get('transaction_kind') == 'income'

    async def transaction_start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = await require_login(update)
        if user is None:
            return ConversationHandler.END

        if update.message.text == MainMenu.BTN_INCOME:
            context.user_data['transaction_kind'] = 'income'
        else:
            context.user_data['transaction_kind'] = 'expense'

        await update.message.reply_text(
            f'موجودی فعلی: {Formatters.money(user.balance)}\nمبلغ را به تومان وارد کن:',
            reply_markup=MainMenu.cancel_menu)
        return self.AMOUNT

    async def get_amount(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        amount = Validators.parse_amount(update.message.text)

        if amount is None:
            await update.message.reply_text('مبلغ نامعتبر است؛ یک عدد صحیح مثبت (حداکثر یک میلیارد) وارد کن:')
            return self.AMOUNT

        if not self.is_income(context):
            user = await require_login(update)
            if user is None:
                return ConversationHandler.END

            if amount > user.balance:
                await update.message.reply_text(
                    f'موجودی کافی نیست. موجودی فعلی: {Formatters.money(user.balance)}\n'
                    'مبلغ کمتری وارد کن یا لغو را بزن.')
                return self.AMOUNT

        context.user_data['transaction_amount'] = amount

        keyboard = TransactionMenu.income_categories if self.is_income(context) \
            else TransactionMenu.expense_categories
        await update.message.reply_text('دسته‌بندی را انتخاب کن:', reply_markup=keyboard)
        return self.CATEGORY

    async def get_category(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if self.is_income(context):
            categories, keyboard = TransactionMenu.income_list, TransactionMenu.income_categories
        else:
            categories, keyboard = TransactionMenu.expense_list, TransactionMenu.expense_categories

        if update.message.text not in categories:
            await update.message.reply_text('یکی از دسته‌های روی صفحه‌کلید را انتخاب کن:', reply_markup=keyboard)
            return self.CATEGORY
<<<<<<< HEAD

        context.user_data['transaction_category'] = update.message.text
=======
        context.user_data["transaction_category"] = update.message.text
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
        await update.message.reply_text(
            'توضیحات را بنویس یا برای رد کردن - بفرست:', reply_markup=MainMenu.cancel_menu)
        return self.DESCRIPTION

    async def get_description(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        text = update.message.text.strip()
        description = '' if text == '-' else text

        if description and not Validators.validate_text(description):
<<<<<<< HEAD
            await update.message.reply_text('توضیحات حداکثر ۲۵۰ کاراکتر باشد؛ دوباره بنویس:')
            return self.DESCRIPTION

        amount = context.user_data.get('transaction_amount')
        category = context.user_data.get('transaction_category')
        income = self.is_income(context)
=======
            await update.message.reply_text("توضیحات حداکثر ۲۵۰ کاراکتر باشد؛ دوباره بنویس:")
            return self.DESCRIPTION

        telegram_id = str(update.effective_user.id)
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f

        try:
            async with SessionLocal() as session, session.begin():
                user = await UserRepository(session).get_by_tel_id(str(update.effective_user.id))
                if user is None:
                    await update.message.reply_text(Message.LOGIN_REQUIRED, reply_markup=MainMenu.auth_menu)
                    self.clear_data(context)
                    return ConversationHandler.END

<<<<<<< HEAD
                service = AccountService(session)
                if income:
                    await service.deposit(user, amount, category, description=description)
                else:
                    await service.withdraw(user, amount, category, description=description)
=======
                    account_service = AccountService(session)
                    if kind == "income":
                        await account_service.deposit(
                            user, amount, category, is_shared=False, description=description
                        )
                    else:
                        await account_service.withdraw(
                            user, amount, category, is_shared=False, description=description
                        )
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f

            await update.message.reply_text(
                'تراکنش با موفقیت ذخیره شد.\n'
                f"نوع: {'درآمد' if income else 'هزینه'}\n"
                f'مبلغ: {Formatters.money(amount)}\n'
                f'دسته: {category}\n'
                f"توضیحات: {description or 'ندارد'}\n"
                f'موجودی: {Formatters.money(user.balance)}',
                reply_markup=MainMenu.main_menu)

        except ValueError as error:
            await update.message.reply_text(str(error), reply_markup=MainMenu.main_menu)

        except Exception:
            logger.exception('Transaction service error')
            await update.message.reply_text('ذخیره تراکنش انجام نشد.', reply_markup=MainMenu.main_menu)

        self.clear_data(context)
        return ConversationHandler.END

    async def cancel_transaction(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        self.clear_data(context)
        await update.message.reply_text('ثبت تراکنش لغو شد.', reply_markup=MainMenu.main_menu)
        return ConversationHandler.END

    def get_handler(self):
        normal_text = filters.TEXT & ~filters.COMMAND & ~filters.Text([MainMenu.BTN_CANCEL])

        return ConversationHandler(
            entry_points=[
                MessageHandler(filters.Text([MainMenu.BTN_INCOME, MainMenu.BTN_EXPENSE]), self.transaction_start)
            ],
            states={
                self.AMOUNT: [MessageHandler(normal_text, self.get_amount)],
                self.CATEGORY: [MessageHandler(normal_text, self.get_category)],
                self.DESCRIPTION: [MessageHandler(normal_text, self.get_description)],
            },
            fallbacks=[
                CommandHandler('cancel', self.cancel_transaction),
                MessageHandler(filters.Text([MainMenu.BTN_CANCEL]), self.cancel_transaction),
            ],
        )
