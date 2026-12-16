from telegram import ReplyKeyboardMarkup
from interfaces.keyboards.main_menu import MainMenu


class GroupMenu:
    """صفحه‌کلید مربوط به مدیریت گروه‌های مالی."""

    BTN_NEW_GROUP = "➕ ساخت گروه"
    BTN_ADD_MEMBER = "👤 افزودن عضو"
    BTN_SHARED_EXPENSE = "🧾 ثبت هزینه مشترک"
    BTN_MY_GROUPS = "📋 گروه‌های من"

    menu = ReplyKeyboardMarkup(
        [
            [BTN_NEW_GROUP, BTN_ADD_MEMBER],
            [BTN_SHARED_EXPENSE, BTN_MY_GROUPS],
            [MainMenu.BTN_BACK],
        ], resize_keyboard=True,
    )
