from telegram import ReplyKeyboardMarkup
from interfaces.keyboards.main_menu import MainMenu


class AdminMenu:
    """صفحه‌کلید پنل ادمین."""

    BTN_STATS = "📈 آمار ربات"
    BTN_USERS = "👥 فهرست کاربران"
    BTN_USER_INFO = "🔍 اطلاعات کاربر"

    menu = ReplyKeyboardMarkup(
        [
            [BTN_STATS, BTN_USERS],
            [BTN_USER_INFO],
            [MainMenu.BTN_BACK],
        ], resize_keyboard=True,
    )
