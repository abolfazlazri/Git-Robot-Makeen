from telegram import Update
from telegram.ext import ContextTypes , MessageHandler , filters
from interfaces.keyboards.main_menu import MainMenu
from interfaces.keyboards.groups import GroupMenu


class GroupHandler:
    async def group_start(self , updat: Update , context: ContextTypes.DEFAULT_TYPE):
        await updat.message.reply_text('مدریت گروه ها' , reply_markup=GroupMenu.menu)

    async def group_action(self , updat: Update , context: ContextTypes.DEFAULT_TYPE):
        action = updat.message.text(...)


    def get_handlers(self):
        return [
            MessageHandler(
                filters.TEXT([MainMenu.BTN_GROUP]),
                self.group_start
            ),
            MessageHandler(
                filters.TEXT([
                    GroupMenu.BTN_NEW_GROUP , GroupMenu.BTN_ADD_MEMBER , GroupMenu.BTN_SHARED_EXPENSE , GroupMenu.BTN_MY_GROUPS
                ]) , self.group_action
            )
        ]