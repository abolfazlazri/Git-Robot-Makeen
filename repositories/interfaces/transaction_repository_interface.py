
from abc import ABC, abstractmethod
from datetime import datetime
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.transaction import Transaction


class TransactionRepositoryInterface(ABC):

    @abstractmethod
    def add(self, transaction: Transaction) -> Transaction:
        pass

    @abstractmethod
    def get_by_id(self, transaction_id: int) -> Transaction | None:
        pass

    @abstractmethod
    def get_by_user_id(self, user_id: int) -> list[Transaction]:
        pass

    @abstractmethod
    def get_by_category(
        self,
        user_id: int,
        category_name: str
    ) -> list[Transaction]:
        pass

    @abstractmethod
    def get_by_date_range(
        self,
        user_id: int,
        start_date: datetime,
        end_date: datetime
    ) -> list[Transaction]:
        pass

    @abstractmethod
    def get_by_type(
        self,
        user_id: int,
        transaction_type: str
    ) -> list[Transaction]:
        pass

    @abstractmethod
    def update(self, transaction: Transaction) -> Transaction:
        pass

    @abstractmethod
    def delete(self, transaction_id: int) -> bool:
        pass
