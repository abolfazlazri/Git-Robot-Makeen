from telegram import ReplyKeyboardMarkup
from interfaces.keyboards.main_menu import MainMenu
from enums.deposit_transaction_category import DepositCategory


class TransactionMenu:
    """صفحه‌کلید دسته‌بندی تراکنش‌ها."""

    income_categories = ReplyKeyboardMarkup(
        [
            [DepositCategory.SALARY.value, DepositCategory.GIFT.value],
            [DepositCategory.SALES.value, DepositCategory.REFUND.value],
            [DepositCategory.PORTION.value, DepositCategory.OTHER.value],
            [MainMenu.BTN_CANCEL],
        ], resize_keyboard=True,
    )

    expense_categories = ReplyKeyboardMarkup(
        [
            ["🍔 خوراک", "🚗 حمل‌ونقل"],
            ["🛍 خرید", "🏠 خانه"],
            ["🎮 تفریح", "📦 سایر"],
            [MainMenu.BTN_CANCEL],
        ], resize_keyboard=True,
    )
