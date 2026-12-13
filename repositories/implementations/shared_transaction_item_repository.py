
from sqlalchemy import select

from models.shared_transaction_item import SharedTransactionItem
from repositories.interfaces.shared_transaction_item_repository_interface import (
    ExpenseShareRepositoryInterface
)


class ExpenseShareRepository(ExpenseShareRepositoryInterface):

    def __init__(self, session):
        self.session = session

    def add(self, expense_share: SharedTransactionItem) -> SharedTransactionItem:
        self.session.add(expense_share)
        self.session.flush()
        return expense_share

    def get_by_id(self, share_id: int) -> SharedTransactionItem | None:
        stmt = select(SharedTransactionItem).where(
            SharedTransactionItem.id == share_id
        )
        return self.session.scalar(stmt)

    def get_by_user_id(self, user_id: int) -> list[SharedTransactionItem]:
        stmt = select(SharedTransactionItem).where(
            SharedTransactionItem.user_id == user_id
        )
        return self.session.scalars(stmt).all()

    def get_by_transaction_id(
        self, transaction_id: int
    ) -> list[SharedTransactionItem]:

        stmt = select(SharedTransactionItem).where(
            SharedTransactionItem.tra_id == transaction_id
        )
        return self.session.scalars(stmt).all()

    def get_by_status(self, status: str) -> list[SharedTransactionItem]:
        stmt = select(SharedTransactionItem).where(
            SharedTransactionItem.status == status
        )
        return self.session.scalars(stmt).all()

    def update(self, expense_share: SharedTransactionItem) -> SharedTransactionItem:
        return self.session.merge(expense_share)

    def delete(self, share_id: int) -> bool:
        expense_share = self.get_by_id(share_id)

        if expense_share is None:
            return False

        self.session.delete(expense_share)
        self.session.flush()
        return True
