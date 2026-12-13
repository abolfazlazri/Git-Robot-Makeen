
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.shared_transaction import SharedTransaction


class SharedTransactionRepositoryInterface(ABC):

    @abstractmethod
    def add(self, share_transaction: SharedTransaction) -> SharedTransaction:
        pass

    @abstractmethod
    def get_by_id(self, share_id: int) -> SharedTransaction | None:
        pass

    @abstractmethod
    def get_by_transaction_id(
        self, transaction_id: int
    ) -> SharedTransaction | None:
        pass

    @abstractmethod
    def get_all(self) -> list[SharedTransaction]:
        pass

    @abstractmethod
    def update(self, share_transaction: SharedTransaction) -> SharingExpenses:
        pass

    @abstractmethod
    def delete(self, share_id: int) -> bool:
        pass
