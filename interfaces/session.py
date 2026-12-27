from config.settings import ADMIN_IDS
from interfaces.keyboards.main_menu import MainMenu
from repositories.implementations.user_repository import UserRepository
from utils.database import SessionLocal
from utils.message import Message


async def require_login(update):

    async with SessionLocal() as session:
        user = await UserRepository(session).get_by_tel_id(str(update.effective_user.id))

    if user is None:
        await update.effective_message.reply_text(
            Message.LOGIN_REQUIRED, reply_markup=MainMenu.auth_menu)
    return user


async def require_admin(update):

    if update.effective_user.id in ADMIN_IDS:
        return True

    await update.effective_message.reply_text(Message.ADMIN_ONLY)
    return False
