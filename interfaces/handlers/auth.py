import logging
from telegram import Update
from telegram.ext import ContextTypes, ConversationHandler, CommandHandler, MessageHandler, filters

from interfaces.keyboards.main_menu import MainMenu
from services.auth_service import AuthService
<<<<<<< HEAD
from utils.database import SessionLocal
from utils.message import Message
from utils.validators import Validators

logger = logging.getLogger(__name__)
=======
from utils.rate_limit import LoginLimiter
from interfaces.handlers.admin import AdminHandler
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f


class AuthHandler:
    """مکالمه‌ی چندمرحله‌ای ثبت‌نام و ورود."""

    USERNAME, PASSWORD = range(2)

    def __init__(self):
        self.limiter = LoginLimiter()

    @staticmethod
    def clear_data(context):
        context.user_data.pop('auth_username', None)
        context.user_data.pop('auth_action', None)

    async def auth_start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if update.message.text == MainMenu.BTN_REGISTER:
            context.user_data['auth_action'] = 'register'
        else:
            context.user_data['auth_action'] = 'login'

        await update.message.reply_text('نام کاربری را وارد کن:', reply_markup=MainMenu.cancel_menu)
        return self.USERNAME

    async def get_username(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        username = update.message.text.strip()

        if not Validators.validate_username(username):
            await update.message.reply_text(
                'نام کاربری باید ۳ تا ۳۰ کاراکتر و شامل حروف انگلیسی، عدد یا _ باشد.')
            return self.USERNAME

        context.user_data['auth_username'] = username
        await update.message.reply_text('رمز عبور را وارد کن:')
        return self.PASSWORD

    async def get_password(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        password = update.message.text

        # پیام حاوی رمز از چت پاک می‌شود.
        try:
            await update.message.delete()
        except Exception:
            pass

        if not Validators.validate_password(password):
            await update.effective_message.reply_text('رمز عبور باید حداقل ۸ کاراکتر باشد. دوباره وارد کن:')
            return self.PASSWORD

        telegram_user = update.effective_user
<<<<<<< HEAD
        username = context.user_data.get('auth_username')
        action = context.user_data.get('auth_action')
=======
        username = context.user_data.get("auth_username")
        action = context.user_data.get("auth_action")
        limit_key = str(telegram_user.id)

        if action == "login" and self.limiter.is_blocked(limit_key):
            await update.effective_message.reply_text(
                "تلاش‌های ناموفق زیاد بود. چند دقیقه بعد دوباره امتحان کن.",
                reply_markup=MainMenu.auth_menu
            )
            self.clear_data(context)
            return ConversationHandler.END
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f

        try:
            async with SessionLocal() as session, session.begin():
                auth_service = AuthService(session)
                tel_id = str(telegram_user.id)

<<<<<<< HEAD
                if action == 'register':
                    await auth_service.register(username, password, tel_id, telegram_user.first_name or '')
                else:
                    await auth_service.login(username, password, tel_id)
=======
            async with SessionLocal() as session:
                async with session.begin():
                    auth_service = AuthService(session)

                    tel_id = str(telegram_user.id)
                    if action == "register":
                        user = await auth_service.register(
                            username, password, tel_id, telegram_user.first_name or ""
                        )
                    else:
                        user = await auth_service.login(username, password, tel_id)

            self.limiter.reset(limit_key)
            context.user_data["is_logged_in"] = True
            context.user_data["user_id"] = user.id

            keyboard = (
                MainMenu.admin_main_menu
                if AdminHandler.is_admin(telegram_user.id)
                else MainMenu.main_menu
            )
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f

            await update.effective_message.reply_text(
                'ورود / ثبت‌نام با موفقیت انجام شد.', reply_markup=MainMenu.main_menu)

        except ValueError as error:
<<<<<<< HEAD
            await update.effective_message.reply_text(str(error), reply_markup=MainMenu.auth_menu)
=======
            if action == "login":
                self.limiter.add_fail(limit_key)
            await update.effective_message.reply_text(
                str(error),
                reply_markup=MainMenu.auth_menu
            )

        except Exception as error:
            print("Auth service error:", error)
            traceback.print_exc()
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f

        except Exception:
            logger.exception('Auth service error')
            await update.effective_message.reply_text(
                'خطا در ارتباط با سرویس احراز هویت.', reply_markup=MainMenu.auth_menu)

        self.clear_data(context)
        return ConversationHandler.END

    async def cancel_auth(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        self.clear_data(context)
        await update.message.reply_text(Message.CANCELED, reply_markup=MainMenu.auth_menu)
        return ConversationHandler.END

    def get_handler(self):
        normal_text = filters.TEXT & ~filters.COMMAND & ~filters.Text([MainMenu.BTN_CANCEL])

        return ConversationHandler(
            entry_points=[
                MessageHandler(filters.Text([MainMenu.BTN_REGISTER, MainMenu.BTN_LOGIN]), self.auth_start)
            ],
            states={
                self.USERNAME: [MessageHandler(normal_text, self.get_username)],
                self.PASSWORD: [MessageHandler(normal_text, self.get_password)],
            },
            fallbacks=[
                CommandHandler('cancel', self.cancel_auth),
                MessageHandler(filters.Text([MainMenu.BTN_CANCEL]), self.cancel_auth),
            ],
        )
