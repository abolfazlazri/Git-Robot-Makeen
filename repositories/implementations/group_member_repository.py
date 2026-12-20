from sqlalchemy import select
from models.group_member import GroupMember
from repositories.interfaces.group_member_repository_interface import IGroupMemberRepository
from repositories.implementations.base_repository import BaseRepository


class GroupMemberRepository(BaseRepository, IGroupMemberRepository):

    def __init__(self, session):
        super().__init__(session, GroupMember)

    async def get_by_group_id(self, group_id: int) -> list[GroupMember]:
<<<<<<< HEAD
        stmt = select(GroupMember).where(
            GroupMember.group_id == group_id).order_by(GroupMember.id)

        result = await self.session.scalars(stmt)

        return list(result.all())

    async def get_member(self, group_id: int, user_id: int) -> GroupMember | None:
        stmt = select(GroupMember).where(
            GroupMember.group_id == group_id,
            GroupMember.user_id == user_id)

=======
        stmt = select(GroupMember).where(GroupMember.group_id == group_id).order_by(GroupMember.id)
        return list((await self.session.scalars(stmt)).all())

    async def get_member(self, group_id: int, user_id: int) -> GroupMember | None:
        stmt = select(GroupMember).where(
            GroupMember.group_id == group_id, GroupMember.user_id == user_id)
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
        return await self.session.scalar(stmt)
