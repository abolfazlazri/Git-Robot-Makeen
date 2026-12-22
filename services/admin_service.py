from models.user import User
from repositories.implementations.transaction_repository import TransactionRepository
from repositories.implementations.user_repository import UserRepository


class AdminService:

    def __init__(self, session):
        self.user_repository = UserRepository(session)
        self.transaction_repository = TransactionRepository(session)

    async def get_stats(self) -> dict:
        """آمار کلی ربات: تعداد کاربران، تعداد تراکنش‌ها و مجموع موجودی کاربران."""

        return {
            "users": await self.user_repository.count(),
            "transactions": await self.transaction_repository.count_all(),
            "total_balance": await self.user_repository.get_total_balance(),
        }

    async def get_users(self, limit: int = 30) -> list[User]:
        """آخرین کاربران ثبت‌نام‌شده."""

        return await self.user_repository.get_all(limit)

    async def get_user_info(self, username: str) -> tuple[User, int]:
        """کاربر با نام‌کاربری داده‌شده و تعداد تراکنش‌های او را برمی‌گرداند."""

        user = await self.user_repository.get_by_username(username.strip().lower())
        if user is None:
            raise ValueError(f"کاربر {username.strip()} پیدا نشد.")

        transactions = await self.transaction_repository.get_by_user_id(user.id)
        return user, len(transactions)
