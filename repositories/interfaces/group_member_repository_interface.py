from __future__ import annotations
<<<<<<< HEAD
=======

>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
from repositories.interfaces.irepository import IRepository
from abc import abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.group_member import GroupMember


class IGroupMemberRepository(IRepository):

    @abstractmethod
    async def get_by_group_id(self, group_id: int) -> list[GroupMember]:
        pass

    @abstractmethod
    async def get_member(self, group_id: int, user_id: int) -> GroupMember | None:
        pass
