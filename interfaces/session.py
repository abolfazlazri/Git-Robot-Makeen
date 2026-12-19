from interfaces.handlers.admin import AdminHandler
from interfaces.keyboards.main_menu import MainMenu
from repositories.implementations.user_repository import UserRepository
from utils.database import SessionLocal


def main_keyboard(telegram_id):
    if AdminHandler.is_admin(telegram_id):
        return MainMenu.admin_main_menu
    return MainMenu.main_menu


async def require_login(update):
    """کاربر واردشده را برمی‌گرداند؛ اگر وارد نشده باشد پیام می‌دهد."""

    async with SessionLocal() as session:
        user = await UserRepository(session).get_by_tel_id(str(update.effective_user.id))

    if user is None:
        await update.effective_message.reply_text(
            "ابتدا ثبت‌نام کن یا وارد حساب شو.", reply_markup=MainMenu.auth_menu
        )
    return user
