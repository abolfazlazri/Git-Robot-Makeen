from telegram import ReplyKeyboardMarkup
from interfaces.keyboards.main_menu import MainMenu


class SettingsMenu:

    BTN_CHANGE_PASSWORD = "🔑 تغییر رمز عبور"

    menu = ReplyKeyboardMarkup(
        [
            [BTN_CHANGE_PASSWORD],
            [MainMenu.BTN_BACK],
        ], resize_keyboard=True,
    )
