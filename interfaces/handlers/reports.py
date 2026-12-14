from telegram import Update , ReplyKeyboardMarkup
from telegram.ext import ContextTypes , MessageHandler , filters
from interfaces.keyboards.main_menu import MainMenu

class Reporthandlwe:
        BTN_TODAY = 'امروز' 
        BTN_WEEK = 'این هفته'
        BTN_MONTH = 'این ماه'
        BTN_CUSTOM = 'بازه دلخواه'
        REPORT_MENU = ReplyKeyboardMarkup(
                [BTN_TODAY , BTN_WEEK] , [BTN_WEEK , BTN_MONTH] , [MainMenu , BTN_BACK]
                resize_keyboard=True
        ) 

        async def report_start(update: Update , context: ContextTypes.DEFAULT_TYPE):
                await update.message.reply_text