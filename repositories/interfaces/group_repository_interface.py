from __future__ import annotations

from repositories.interfaces.irepository import IRepository
from abc import abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.group import Group


class IGroupRepository(IRepository):

    @abstractmethod
    async def get_by_owner_and_name(self, owner_id: int, name: str) -> Group | None:
        pass

    @abstractmethod
    async def get_by_user_id(self, user_id: int) -> list[Group]:
        pass
