from datetime import datetime
from models.transaction import Transaction
from repositories.implementations.transaction_repository import TransactionRepository
<<<<<<< HEAD
=======
from repositories.implementations.user_repository import UserRepository
from enums.transaction_type import TransactionType
>>>>>>> services


class AccountService:


<<<<<<< HEAD
    # TODO: Retrieve the session from the database
    def __init__(self, session):
        self.transaction_repository = TransactionRepository(session)

    @staticmethod
    def show_balance(user: "User") -> float:
        return user.balance

    def show_transactions(self, user: "User"):
        return self.transaction_repository.get_by_user_id(user.id)

    def deposit(self, user: "User", amount: float, category: str) -> Transaction:
=======
    def __init__(self, session):
        self.transaction_repository = TransactionRepository(session)
        self.user_repository = UserRepository(session)

    @staticmethod
    async def show_balance(user: "User") -> float:
        return user.balance

    async def deposit(
            self,
            user: "User",
            amount: float,
            category: str,
            is_shared: bool
    ) -> Transaction:

>>>>>>> services
        # TODO: decorator
        user.balance += amount

        transaction = Transaction(
            user_id = user.id,
            amount = amount,
            category = category,
<<<<<<< HEAD
            transaction_type = "deposit",
            created_at = datetime.now(),
            is_shared = False
        )
        self.transaction_repository.add(transaction)
        return transaction

    def withdraw(self, user: "User", amount: float, category: str, is_shared: bool) -> Transaction:
=======
            transaction_type =  TransactionType.DEPOSIT.value,
            created_at = datetime.now(),
            is_shared = is_shared
        )
        await self.transaction_repository.add(transaction)
        await self.user_repository.update(user)
        return transaction

    async def withdraw(
            self,
            user: "User",
            amount: float,
            category: str,
            is_shared: bool
    ) -> Transaction:

>>>>>>> services
        # TODO: decorator
        user.balance -= amount

        transaction = Transaction(
            user_id = user.id,
            amount = amount,
            category = category,
<<<<<<< HEAD
            transaction_type =  "withdraw",
            created_at = datetime.now(),
            is_shared = is_shared
        )
        self.transaction_repository.add(transaction)
        return transaction
=======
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
>>>>>>> services
