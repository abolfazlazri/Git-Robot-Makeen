from datetime import datetime
from models.transaction import Transaction
from repositories.implementations.transaction_repository import TransactionRepository


class AccountService:


    # TODO: Retrieve the session from the database
    def __init__(self, session):
        self.transaction_repository = TransactionRepository(session)

    @staticmethod
    def show_balance(user: "User") -> float:
        return user.balance

    def show_transactions(self, user: "User"):
        return self.transaction_repository.get_by_user_id(user.id)

    def deposit(self, user: "User", amount: float, category: str) -> Transaction:
        # TODO: decorator
        user.balance += amount

        transaction = Transaction(
            user_id = user.id,
            amount = amount,
            category = category,
            transaction_type = "deposit",
            created_at = datetime.now(),
            is_shared = False
        )
        self.transaction_repository.add(transaction)
        return transaction

    def withdraw(self, user: "User", amount: float, category: str, is_shared: bool) -> Transaction:
        # TODO: decorator
        user.balance -= amount

        transaction = Transaction(
            user_id = user.id,
            amount = amount,
            category = category,
            transaction_type =  "withdraw",
            created_at = datetime.now(),
            is_shared = is_shared
        )
        self.transaction_repository.add(transaction)
        return transaction