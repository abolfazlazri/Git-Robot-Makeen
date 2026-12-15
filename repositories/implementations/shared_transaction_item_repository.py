from sqlalchemy import select
from models.shared_transaction_item import SharedTransactionItem
from repositories.interfaces.shared_transaction_item_repository_interface import (
    ISharedTransactionItemRepository)
from repositories.implementations.base_repository import BaseRepository


class SharedTransactionItemRepository(ISharedTransactionItemRepository, BaseRepository):

    def __init__(self, session):
        super().__init__(session, SharedTransactionItem)

    async def get_by_user_id(self, user_id: int) -> list[SharedTransactionItem]:
        stmt = select(SharedTransactionItem).where(
            SharedTransactionItem.user_id == user_id)
        return await self.session.scalars(stmt).all()

    async def get_by_transaction_id(self, transaction_id: int) -> list[SharedTransactionItem]:
        stmt = select(SharedTransactionItem).where(
            SharedTransactionItem.transaction_id == transaction_id)
        return await self.session.scalars(stmt).all()

    async def get_by_user_and_status(self, user_id: int, status: str) -> list[SharedTransactionItem]:
        stmt = select(SharedTransactionItem).where(
            SharedTransactionItem.user_id == user_id,
            SharedTransactionItem.status == status)
        
        result = await self.session.scalars(stmt)

        return result.all()
    
    async def delete(self, share_id: int) -> bool:
        shared_transaction_item = await self.get_by_id(share_id)

        if shared_transaction_item is None:
            return False

        await self.session.delete(shared_transaction_item)
        await self.session.flush()
        return True
