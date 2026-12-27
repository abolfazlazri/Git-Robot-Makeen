from telegram import ReplyKeyboardMarkup
from interfaces.keyboards.main_menu import MainMenu
from enums.deposit_transaction_category import DepositCategory
from enums.withdraw_transaction_category import WithdrawCategory


def build_keyboard(categories):

    rows = [categories[i:i + 2] for i in range(0, len(categories), 2)]
    rows.append([MainMenu.BTN_CANCEL])
    return ReplyKeyboardMarkup(rows, resize_keyboard=True)


class TransactionMenu:

    income_list = [category.value for category in DepositCategory]
    expense_list = [category.value for category in WithdrawCategory]

    income_categories = build_keyboard(income_list)
    expense_categories = build_keyboard(expense_list)
