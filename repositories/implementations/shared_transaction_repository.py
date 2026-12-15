from sqlalchemy import select
from models.shared_transaction import SharedTransaction
from repositories.interfaces.shared_transaction_repository_interface import (
    ISharedTransactionRepository)
from repositories.implementations.base_repository import BaseRepository


class SharedTransactionRepository(ISharedTransactionRepository, BaseRepository):

    def __init__(self, session):
        super().__init__(session, SharedTransaction)

    async def __init__(self, session):
        self.session = session

    async def get_by_transaction_id(self, transaction_id: int) -> SharedTransaction | None:
        stmt = select(SharedTransaction).where(
            SharedTransaction.transaction_id == transaction_id)
        return await self.session.scalar(stmt)

    async def get_all(self) -> list[SharedTransaction]:
        stmt = select(SharedTransaction)
        return await self.session.scalars(stmt).all()

    async def delete(self, share_id: int) -> bool:
        shared_transaction = await self.get_by_id(share_id)

        if shared_transaction is None:
            return False

        await self.session.delete(shared_transaction)
        await self.session.flush()
        return True
