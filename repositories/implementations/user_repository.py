from sqlalchemy import func, select, update
from models.user import User
from repositories.interfaces.user_repository_interface import IUserRepository
from repositories.implementations.base_repository import BaseRepository


class UserRepository(BaseRepository, IUserRepository):

    def __init__(self, session):
        super().__init__(session, User)
        
    async def get_by_tel_id(self, tel_id: str) -> User | None:
        stmt = select(User).where(User.tel_id == tel_id)
        return await self.session.scalar(stmt)

    async def unlink_tel_id(self, tel_id: str) -> None:
        """هر حساب تلگرام فقط به یک کاربر وصل می‌ماند."""
        await self.session.execute(
            update(User).where(User.tel_id == tel_id).values(tel_id=None))

    async def get_by_username(self, username: str) -> User | None:
        stmt = select(User).where(func.lower(User.username) == username.lower())
        return await self.session.scalar(stmt)

    async def get_by_id_for_update(self, user_id: int) -> User | None:
        """ردیف کاربر را با قفل (SELECT ... FOR UPDATE) تا پایان تراکنش می‌خواند."""
        stmt = select(User).where(User.id == user_id).with_for_update()
        return await self.session.scalar(stmt)
