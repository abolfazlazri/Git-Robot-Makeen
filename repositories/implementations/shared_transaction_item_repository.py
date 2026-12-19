from sqlalchemy import select
from models.shared_transaction_item import SharedTransactionItem
from repositories.interfaces.shared_transaction_item_repository_interface import (
    ISharedTransactionItemRepository)
from models.transaction import Transaction
from models.shared_transaction import SharedTransaction
from repositories.implementations.base_repository import BaseRepository


class SharedTransactionItemRepository(BaseRepository, ISharedTransactionItemRepository):

    def __init__(self, session):
        super().__init__(session, SharedTransactionItem)

    async def get_by_id_for_update(self, item_id: int) -> SharedTransactionItem | None:
        """سهم را قفل می‌کند تا دو پرداخت هم‌زمان یک بدهی را دوبار تسویه نکنند."""
        stmt = (select(SharedTransactionItem)
                .where(SharedTransactionItem.id == item_id)
                .with_for_update())
        return await self.session.scalar(stmt)

    async def get_by_user_id(self, user_id: int) -> list[SharedTransactionItem]:
        stmt = select(SharedTransactionItem).where(
            SharedTransactionItem.user_id == user_id)

        result = await self.session.scalars(stmt)

        return list(result.all())
    
    async def get_by_transaction_id(self, transaction_id: int) -> list[SharedTransactionItem]:

        stmt = (select(SharedTransactionItem)
                .join(SharedTransaction)
                .where(SharedTransaction.transaction_id == transaction_id))

        result = await self.session.scalars(stmt)

        return list(result.all())


    async def get_by_status(self, status: str) -> list[SharedTransactionItem]:
        stmt = select(SharedTransactionItem).where(
            SharedTransactionItem.status == status)
        return list((await self.session.scalars(stmt)).all())

    async def get_by_creditor_and_status(self, user_id: int, status: str) -> list[SharedTransactionItem]:
        stmt = (
            select(SharedTransactionItem)
            .join(SharedTransaction)
            .join(Transaction)
            .where(Transaction.user_id == user_id, SharedTransactionItem.status == status)
        )
        return list((await self.session.scalars(stmt)).all())

        
    async def get_by_user_and_status(self, user_id: int, status: str) -> list[SharedTransactionItem]:
        stmt = select(SharedTransactionItem).where(
            SharedTransactionItem.user_id == user_id,
            SharedTransactionItem.status == status)
        
        result = await self.session.scalars(stmt)

        return list(result.all())
    
    async def delete(self, share_id: int) -> bool:
        shared_transaction_item = await self.get_by_id(share_id)

        if shared_transaction_item is None:
            return False

        await self.session.delete(shared_transaction_item)
        await self.session.flush()
        return True
