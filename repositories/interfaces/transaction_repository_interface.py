from __future__ import annotations
from repositories.interfaces.irepository import IRepository
from abc import abstractmethod
from datetime import datetime
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.transaction import Transaction

class ITransactionRepository(IRepository):

    @abstractmethod
    async def get_by_user_id(self, user_id: int) -> list[Transaction]:
        pass

    @abstractmethod
    async def get_by_category(self, user_id: int, category_name: str) -> list[Transaction]:
        pass

    @abstractmethod
    async def get_by_date_range(self, user_id: int, start_date: datetime, end_date: datetime) -> list[Transaction]:
        pass

    @abstractmethod
    async def get_category_totals(self, user_id: int, start_date: datetime, end_date: datetime) -> list[tuple]:
        """(نام دسته، نوع تراکنش، مجموع مبلغ، تعداد) برای هر دسته در بازه‌ی زمانی."""
        pass

    @abstractmethod
    async def get_by_type(self, user_id: int, transaction_type: str) -> list[Transaction]:
        pass

    @abstractmethod
    async def delete(self, transaction_id: int) -> bool:
        pass

    @abstractmethod
    async def count_all(self) -> int:
        pass
