
from sqlalchemy import select

from models.transaction import Transaction
from models.shared_transaction_item import SharedTransactionItem
from repositories.interfaces.shared_transaction_item_repository_interface import (
    SharedTransactionItemRepositoryInterface
)


class SharedTransactionItemRepository(SharedTransactionItemRepositoryInterface):

    def __init__(self, session):
        self.session = session

    def add(self, shared_transaction_item: SharedTransactionItem) -> SharedTransactionItem:
        self.session.add(shared_transaction_item)
        self.session.flush()
        return shared_transaction_item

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
            SharedTransactionItem.transaction_id == transaction_id
        )
        return self.session.scalars(stmt).all()

    def get_by_status(self, status: str) -> list[SharedTransactionItem]:
        stmt = select(SharedTransactionItem).where(
            SharedTransactionItem.status == status
        )
        return self.session.scalars(stmt).all()

    def update(self, shared_transaction_item: SharedTransactionItem) -> SharedTransactionItem:
        return self.session.merge(shared_transaction_item)

    def delete(self, share_id: int) -> bool:
        shared_transaction_item = self.get_by_id(share_id)

        if shared_transaction_item is None:
            return False

        self.session.delete(shared_transaction_item)
        self.session.flush()
        return True

    def get_shared_transaction_item_with_category(self, transaction_id):
        stmt = (
            select(SharedTransactionItem, Transaction.category_name)
            .join(Transaction, SharedTransactionItem.transaction_id == Transaction.id)
            .where(SharedTransactionItem.transaction_id == Transaction.id)
        )
        return self.session.execute(stmt).all()
    