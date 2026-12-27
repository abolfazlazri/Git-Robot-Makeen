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
        stmt = select(User).where(User.username == username)
        return await self.session.scalar(stmt)

    async def get_by_email(self, email: str) -> User | None:
        stmt = select(User).where(User.email == email)
        return await self.session.scalar(stmt)

    async def get_all(self, limit: int) -> list[User]:
        stmt = select(User).order_by(User.id.desc()).limit(limit)
        result = await self.session.scalars(stmt)
        return list(result.all())

    async def count(self) -> int:
        return await self.session.scalar(select(func.count(User.id))) or 0

    async def get_total_balance(self) -> int:
        return int(await self.session.scalar(select(func.sum(User.balance))) or 0)

    async def get_for_update(self, user_id: int) -> User | None:
        stmt = (select(User).where(User.id == user_id)
                .with_for_update(key_share=True)   # FOR NO KEY UPDATE
                .execution_options(populate_existing=True))
        return await self.session.scalar(stmt)
