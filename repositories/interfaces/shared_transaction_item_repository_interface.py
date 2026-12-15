
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.shared_transaction_item import SharedTransactionItem


class SharedTransactionItemRepositoryInterface(ABC):

    @abstractmethod
    def add(self, expense_share: SharedTransactionItem) -> SharedTransactionItem:
        pass

    @abstractmethod
    def get_by_id(self, share_id: int) -> SharedTransactionItem | None:
        pass

    @abstractmethod
    def get_by_user_id(self, user_id: int) -> list[SharedTransactionItem]:
        pass

    @abstractmethod
    def get_by_transaction_id(
        self, transaction_id: int
    ) -> list[SharedTransactionItem]:
        pass

    @abstractmethod
    def get_by_status(self, status: str) -> list[SharedTransactionItem]:
        pass

    @abstractmethod
    def update(self, expense_share: SharedTransactionItem) -> SharedTransactionItem:
        pass

    @abstractmethod
    def delete(self, share_id: int) -> bool:
        pass
