from telegram import Update
from telegram.ext import ContextTypes, ConversationHandler, CommandHandler, MessageHandler, filters

from interfaces.keyboards.main_menu import MainMenu
from utils.validators import Validators


class AuthHandler:

    USERNAME, PASSWORD = 0 , 1

    @staticmethod
    def clear_data(context):
        context.user_data.pop('auth_username', None)
        context.user_data.pop('auth_action', None)

    async def auth_start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if update.message.text == MainMenu.BTN_REGISTER:
            context.user_data['auth_action'] = 'register'
        else:
            context.user_data['auth_action'] = 'login'

        await update.message.reply_text('نام کاربری را وارد کن', reply_markup=MainMenu.cancel_menu)

        return self.USERNAME

    async def grt_user_name(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        username = update.message.text.strip()

        if not Validators.validate_username(username):
            await update.message.reply_text('نام کاربری باید بین 3 تا 30 عدد کارکتر داشته باشد')

            context.user_data['auth_username'] = username

            await update.message.reply_text('رمز عبور را وارد کن')
            return self.PASSWORD

    async def get_password(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        password = update.message.text
        try:
            await update.message.delete()

        except Exception:
            ...

        if not Validators.validate_password(password):
            await update._effective_message.reply_text('''رمز عبور باید حداقل 8 کارکتر باشد
            دوباره وارد کن''')

            return self.PASSWORD

        telegram_id = update.effective_user.id
        udername = context.user_data.get('auth_username')
        action = context.user_data.get('auth_action')

        try:
            #   TODO: from services.auth_services import register_user , login_user

            if action == 'register':
                result = await register_user(telegram_id, udername, password)
            elif action == 'login':
                result = await login_user(telegram_id, udername, password)

            else:
                result = False

            if result:
                context.user_data['is_logged_in'] = True
                await update.effective_message.reply_text('ورود / ثبت نام با موفقیت انجام شد', reply_markup=MainMenu.main_menu)

            else:
                await update.effective_message.reply_text('اطلاعات صحیح نیست یا عملیات انجام نشد', reply_markup=MainMenu.auth_menu)

        except Exception as error:
            print('auth services error', error)
            await update.effective_message.reply_text('خطا در ارتباط با سرویس', reply_markup=MainMenu.auth_menu)
        self.clear_data(context)
        return ConversationHandler.END

    async def cancel_auth(self, updat: Update, context: ContextTypes.DEFAULT_TYPE):
        self.clear_data(context)
        await updat.message.reply_text('عملیات لغو شد', reply_markup=MainMenu.auth_menu)
        return ConversationHandler.END

    def get_handler(self):
        normal_text = filters.TEXT & ~filters.COMMAND & ~filters.TEXT(
            [MainMenu.BTN_CANCEL])
        return ConversationHandler(
            entry_points=[MessageHandler(filters.TEXT(
                [MainMenu.BTN_REGISTER, MainMenu.BTN_LOGIN]), self.auth_start)],

            states={
                self.USERNAME: [MessageHandler(normal_text, self.get_username)],
                self.PASSWORD: [MessageHandler(normal_text, self.get_password)], },

            fallbacks=[
                CommandHandler('cancel', self.cancel_auth),
                MessageHandler(filters.TEXT(
                    [MainMenu.BTN_CANCEL]), self.cancel_auth)
            ]
        )
