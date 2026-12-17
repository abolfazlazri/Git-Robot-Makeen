from telegram import ReplyKeyboardMarkup
from interfaces.keyboards.main_menu import MainMenu


class AdminMenu:
    """دکمه‌های پنل مدیریت."""

    BTN_BACK = "🔙 بازگشت از پنل مدیریت"
    menu = ReplyKeyboardMarkup(
        [[BTN_BACK], [MainMenu.BTN_BACK]],
        resize_keyboard=True,
    )
