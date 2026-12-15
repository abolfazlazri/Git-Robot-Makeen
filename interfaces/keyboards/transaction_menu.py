from telegram import ReplyKeyboardMarkup
from interfaces.keyboards.main_menu import MainMenu


class TransactionMenu:
    """صفحه‌کلید دسته‌بندی تراکنش‌ها."""

    categories = ReplyKeyboardMarkup(
        [
            ["🍔 خوراک", "🚗 حمل‌ونقل"],
            ["🛍 خرید", "🏠 خانه"],
            ["🎮 تفریح", "📦 سایر"],
            [MainMenu.BTN_CANCEL],
        ], resize_keyboard=True,
    )
