
from sqlalchemy import select

from models.shared_transaction import SharedTransaction
from repositories.interfaces.shared_transaction_repository_interface import (
    SharedTransactionRepositoryInterface
)


class SharedTransactionRepository(SharedTransactionRepositoryInterface):

    def __init__(self, session):
        self.session = session

    def add(self, shared_transaction: SharedTransaction) -> SharedTransaction:
        self.session.add(shared_transaction)
        self.session.flush()
        return shared_transaction

    def get_by_id(self, share_id: int) -> SharedTransaction | None:
        stmt = select(SharedTransaction).where(
            SharedTransaction.id == share_id
        )
        return self.session.scalar(stmt)

    def get_by_transaction_id(
        self, transaction_id: int
    ) -> SharedTransaction | None:

        stmt = select(SharedTransaction).where(
            SharedTransaction.transaction_id == transaction_id
        )
        return self.session.scalar(stmt)

    def get_all(self) -> list[SharedTransaction]:
        stmt = select(SharedTransaction)
        return self.session.scalars(stmt).all()

    def update(self, shared_transaction: SharedTransaction) -> SharedTransaction:
        return self.session.merge(shared_transaction)

    def delete(self, share_id: int) -> bool:
        shared_transaction = self.get_by_id(share_id)

        if shared_transaction is None:
            return False

        self.session.delete(shared_transaction)
        self.session.flush()
        return True
