from datetime import date
from models.transaction import Transaction
from models.user import User
from repositories.implementations.transaction_repository import TransactionRepository
from repositories.implementations.user_repository import UserRepository
from enums.transaction_type import TransactionType
from utils.time_helper import TimeHelper



class AccountService:


    def __init__(self, session):
        self.session = session
        self.transaction_repository = TransactionRepository(session)
        self.user_repository = UserRepository(session)

    async def lock_users(self, *users: "User") -> None:
        """قفل ردیف کاربران (FOR UPDATE) به ترتیب id؛ ترتیب ثابت از بن‌بست جلوگیری می‌کند.

        refresh موجودی را هم از دیتابیس تازه می‌کند، پس مقدار کهنهٔ user.balance
        که قبل از قفل خوانده شده بود، دیگر استفاده نمی‌شود.
        """
        for user in sorted({u.id: u for u in users}.values(), key=lambda u: u.id):
            await self.session.refresh(user, with_for_update=True)

    @staticmethod
    async def show_balance(user: "User") -> float:
        return user.balance

    async def deposit(
            self,
            user: "User",
            amount: int,
            category: str,
            is_shared: bool,
            description: str = ""
    ) -> Transaction:

        if amount <= 0:
            raise ValueError("مبلغ باید بیشتر از صفر باشد.")

        await self.lock_users(user)
        user.balance += amount

        transaction = Transaction(
            user_id = user.id,
            amount = amount,
            category_name = category,
            transaction_type =  TransactionType.DEPOSIT.value,
            created_at = TimeHelper.now(),
            is_shared = is_shared,
            description = description or None
        )
        await self.transaction_repository.add(transaction)
        await self.user_repository.update(user)
        return transaction

    async def withdraw(
            self,
            user: "User",
            amount: int,
            category: str,
            is_shared: bool,
            description: str = ""
    ) -> Transaction:

        if amount <= 0:
            raise ValueError("مبلغ باید بیشتر از صفر باشد.")

        await self.lock_users(user)
        if amount > user.balance:
            raise ValueError(f"موجودی کافی نیست. موجودی فعلی: {user.balance:,} تومان")

        user.balance -= amount

        transaction = Transaction(
            user_id = user.id,
            amount = amount,
            category_name = category,
            transaction_type =  TransactionType.WITHDRAW.value,
            created_at = TimeHelper.now(),
            is_shared = is_shared,
            description = description or None
        )
        await self.transaction_repository.add(transaction)
        await self.user_repository.update(user)
        return transaction

    async def show_all_transactions(self, user: "User") -> list[Transaction]:
        return await self.transaction_repository.get_by_user_id(user.id)

    async def show_transactions_filter_by_category(
            self,
            user: "User",
            category: str
    ) -> list[Transaction]:

        return await self.transaction_repository.get_by_category(user.id, category)

    async def show_transactions_filter_by_date(
        self,
        user: "User",
        start_date : date,
        end_date : date
) -> list[Transaction]:

        return await self.transaction_repository.get_by_date_range(
            user.id,
            start_date,
            end_date
        )
