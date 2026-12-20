from interfaces.keyboards.main_menu import MainMenu
from repositories.implementations.user_repository import UserRepository
from utils.database import SessionLocal
from utils.message import Message


async def require_login(update):
    """کاربر واردشده را برمی‌گرداند؛ اگر وارد نشده باشد پیام می‌دهد و None برمی‌گرداند."""

    async with SessionLocal() as session:
        user = await UserRepository(session).get_by_tel_id(str(update.effective_user.id))

    if user is None:
        await update.effective_message.reply_text(
            Message.LOGIN_REQUIRED, reply_markup=MainMenu.auth_menu)
    return user
