from datetime import date, datetime
from models.transaction import Transaction
from models.user import User
from repositories.implementations.transaction_repository import TransactionRepository
from repositories.implementations.user_repository import UserRepository
from enums.transaction_type import TransactionType
from utils.validators import (
    is_amount_positive_decorator,
    is_balance_sufficient_decorator
)



class AccountService:


    def __init__(self, session):
        self.transaction_repository = TransactionRepository(session)
        self.user_repository = UserRepository(session)

    @staticmethod
    async def show_balance(user: "User") -> float:
        return user.balance

    @is_amount_positive_decorator
    async def deposit(
            self,
            user: "User",
            amount: float,
            category: str,
            is_shared: bool
    ) -> Transaction:

        if amount <= 0:
            raise ValueError("مبلغ باید بیشتر از صفر باشد.")

        user.balance += amount

        transaction = Transaction(
            user_id = user.id,
            amount = amount,
            category_name = category,
            transaction_type =  TransactionType.DEPOSIT.value,
            created_at = datetime.now(),
            is_shared = is_shared
        )
        await self.transaction_repository.add(transaction)
        await self.user_repository.update(user)
        return transaction

    @is_amount_positive_decorator
    @is_balance_sufficient_decorator
    async def withdraw(
            self,
            user: "User",
            amount: float,
            category: str,
            is_shared: bool
    ) -> Transaction:

        if amount <= 0:
            raise ValueError("مبلغ باید بیشتر از صفر باشد.")
        if amount > user.balance:
            raise ValueError(f"موجودی کافی نیست. موجودی فعلی: {user.balance:,} تومان")

        user.balance -= amount

        transaction = Transaction(
            user_id = user.id,
            amount = amount,
            category_name = category,
            transaction_type =  TransactionType.WITHDRAW.value,
            created_at = datetime.now(),
            is_shared = is_shared
        )
        await self.transaction_repository.add(transaction)
        await self.user_repository.update(user)
        return transaction

    async def show_all_transactions(self, user: "User") -> list[Transaction]:
        return await self.transaction_repository.get_by_user_id(user.id)

    async def show_transactions_filter_by_category(
            self,
            user: "User",
            category: list[str]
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
