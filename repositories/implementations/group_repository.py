from sqlalchemy import func, select
from models.group import Group
from models.group_member import GroupMember
from repositories.interfaces.group_repository_interface import IGroupRepository
from repositories.implementations.base_repository import BaseRepository


class GroupRepository(BaseRepository, IGroupRepository):

    def __init__(self, session):
        super().__init__(session, Group)

    async def get_by_owner_and_name(self, owner_id: int, name: str) -> Group | None:
        stmt = select(Group).where(
            Group.owner_id == owner_id,
            func.lower(Group.name) == name.lower())
<<<<<<< HEAD

        return await self.session.scalar(stmt)

    async def get_by_user_id(self, user_id: int) -> list[Group]:
=======
        return await self.session.scalar(stmt)

    async def get_by_user_id(self, user_id: int) -> list[Group]:
        """گروه‌هایی که کاربر عضو آن‌هاست (سازنده هم عضو حساب می‌شود)."""
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
        stmt = (select(Group)
                .join(GroupMember, GroupMember.group_id == Group.id)
                .where(GroupMember.user_id == user_id)
                .order_by(Group.id))
<<<<<<< HEAD

        result = await self.session.scalars(stmt)

        return list(result.all())
=======
        return list((await self.session.scalars(stmt)).all())
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
