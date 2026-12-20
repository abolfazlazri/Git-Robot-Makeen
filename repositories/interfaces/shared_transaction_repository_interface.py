from __future__ import annotations
from repositories.interfaces.irepository import IRepository
from abc import abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.shared_transaction import SharedTransaction

class ISharedTransactionRepository(IRepository):

    @abstractmethod
    async def get_by_transaction_id(self, transaction_id: int) -> SharedTransaction | None:
        pass

    @abstractmethod
    async def get_all(self) -> list[SharedTransaction]:
        pass

    @abstractmethod
    async def delete(self, share_id: int) -> bool:
        pass
