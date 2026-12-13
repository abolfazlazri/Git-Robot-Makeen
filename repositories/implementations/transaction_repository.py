
from sqlalchemy import select

from models.transaction import Transaction
from repositories.interfaces.transaction_repository_interface import (
    TransactionRepositoryInterface
)


class TransactionRepository(TransactionRepositoryInterface):

    def __init__(self, session):
        self.session = session

    def add(self, transaction: Transaction) -> Transaction:
        self.session.add(transaction)
        self.session.flush()
        return transaction

    def get_by_id(self, transaction_id: int) -> Transaction | None:
        stmt = select(Transaction).where(
            Transaction.id == transaction_id
        )
        return self.session.scalar(stmt)

    def get_by_user_id(self, user_id: int) -> list[Transaction]:
        stmt = select(Transaction).where(
            Transaction.user_id == user_id
        )
        return self.session.scalars(stmt).all()

    def get_by_category(
        self,
        user_id: int,
        category_name: str
    ) -> list[Transaction]:

        stmt = select(Transaction).where(
            Transaction.user_id == user_id,
            Transaction.category_name == category_name
        )
        return self.session.scalars(stmt).all()

    def get_by_date_range(
        self,
        user_id: int,
        start_date,
        end_date
    ) -> list[Transaction]:

        stmt = select(Transaction).where(
            Transaction.user_id == user_id,
            Transaction.created_at >= start_date,
            Transaction.created_at <= end_date
        )
        return self.session.scalars(stmt).all()

    def get_by_type(
        self,
        user_id: int,
        transaction_type: str
    ) -> list[Transaction]:

        stmt = select(Transaction).where(
            Transaction.user_id == user_id,
            Transaction.transaction_type == transaction_type
        )
        return self.session.scalars(stmt).all()

    def update(self, transaction: Transaction) -> Transaction:
        return self.session.merge(transaction)

    def delete(self, transaction_id: int) -> bool:
        transaction = self.get_by_id(transaction_id)

        if transaction is None:
            return False

        self.session.delete(transaction)
        self.session.flush()
        return True
