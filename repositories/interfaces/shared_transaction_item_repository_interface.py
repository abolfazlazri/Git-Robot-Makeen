from __future__ import annotations
from repositories.interfaces.irepository import IRepository
from abc import abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.shared_transaction_item import SharedTransactionItem

class ISharedTransactionItemRepository(IRepository):

    @abstractmethod
    async def get_by_user_id(self, user_id: int) -> list[SharedTransactionItem]:
        pass

    @abstractmethod
    async def get_by_transaction_id(self, transaction_id: int) -> list[SharedTransactionItem]:
        pass

    @abstractmethod
    async def get_by_creditor_and_status(self, user_id: int, status: str) -> list[SharedTransactionItem]:
        pass

    @abstractmethod
    async def get_by_user_and_status(self, user_id: int, status: str) -> list[SharedTransactionItem]:
        pass

    @abstractmethod
    async def delete(self, share_id: int) -> bool:
        pass
