
from sqlalchemy import select

from models.shared_transaction import SharedTransaction
from repositories.interfaces.shared_transaction_repository_interface import (
    ShareTransactionRepositoryInterface
)


class ShareTransactionRepository(ShareTransactionRepositoryInterface):

    def __init__(self, session):
        self.session = session

    def add(self, share_transaction: SharedTransaction) -> SharedTransaction:
        self.session.add(share_transaction)
        self.session.flush()
        return share_transaction

    def get_by_id(self, share_id: int) -> SharedTransaction | None:
        stmt = select(SharedTransaction).where(
            SharedTransaction.id == share_id
        )
        return self.session.scalar(stmt)

    def get_by_transaction_id(
        self, transaction_id: int
    ) -> SharedTransaction | None:

        stmt = select(SharedTransaction).where(
            SharedTransaction.tr_id == transaction_id
        )
        return self.session.scalar(stmt)

    def get_all(self) -> list[SharedTransaction]:
        stmt = select(SharedTransaction)
        return self.session.scalars(stmt).all()

    def update(self, share_transaction: SharedTransaction) -> SharingExpenses:
        return self.session.merge(share_transaction)

    def delete(self, share_id: int) -> bool:
        share_transaction = self.get_by_id(share_id)

        if share_transaction is None:
            return False

        self.session.delete(share_transaction)
        self.session.flush()
        return True
