from __future__ import annotations
from repositories.interfaces.irepository import IRepository
from abc import abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.user import User


class IUserRepository(IRepository):

    @abstractmethod
    async def get_by_tel_id(self, tel_id: str) -> User | None:
        pass

    @abstractmethod
    async def unlink_tel_id(self, tel_id: str) -> None:
        pass

    @abstractmethod
    async def get_by_username(self, username: str) -> User | None:
        pass

    @abstractmethod
    async def get_by_email(self, email: str) -> User | None:
        pass

    @abstractmethod
    async def get_all(self, limit: int) -> list[User]:
        pass

    @abstractmethod
    async def count(self) -> int:
        pass

    @abstractmethod
    async def get_total_balance(self) -> int:
        pass
