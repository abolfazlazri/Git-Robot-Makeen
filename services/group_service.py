from models.group import Group
from models.group_member import GroupMember
<<<<<<< HEAD
from models.user import User
=======
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
from repositories.implementations.group_repository import GroupRepository
from repositories.implementations.group_member_repository import GroupMemberRepository
from repositories.implementations.user_repository import UserRepository
from utils.validators import Validators


class GroupService:

<<<<<<< HEAD
=======
    MAX_GROUPS_PER_USER = 20

>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
    def __init__(self, session):
        self.group_repository = GroupRepository(session)
        self.group_member_repository = GroupMemberRepository(session)
        self.user_repository = UserRepository(session)

<<<<<<< HEAD
    async def create_group(self, user: User, name: str) -> Group:
        name = name.strip()

=======
    async def create_group(self, user: "User", name: str) -> Group:
        name = name.strip()
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
        if not Validators.validate_text(name, 100):
            raise ValueError("نام گروه باید بین ۱ تا ۱۰۰ کاراکتر باشد.")

        if await self.group_repository.get_by_owner_and_name(user.id, name):
            raise ValueError("گروهی با این نام قبلاً ساخته‌ای.")

<<<<<<< HEAD
        group = await self.group_repository.add(Group(name=name, owner_id=user.id))

        # سازنده‌ی گروه خودش هم عضو گروه است.
        await self.group_member_repository.add(GroupMember(group_id=group.id, user_id=user.id))
        return group

    async def add_member(self, user: User, group_name: str, username: str) -> User:
=======
        if len(await self.group_repository.get_by_user_id(user.id)) >= self.MAX_GROUPS_PER_USER:
            raise ValueError("تعداد گروه‌های تو به حداکثر رسیده است.")

        group = await self.group_repository.add(Group(name=name, owner_id=user.id))
        # سازنده خودش هم عضو گروه است.
        await self.group_member_repository.add(GroupMember(group_id=group.id, user_id=user.id))
        return group

    async def add_member(self, user: "User", group_name: str, username: str) -> "User":
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
        """فقط سازنده‌ی گروه می‌تواند عضو اضافه کند؛ کاربر اضافه‌شده را برمی‌گرداند."""

        group = await self.group_repository.get_by_owner_and_name(user.id, group_name.strip())
        if group is None:
            raise ValueError("گروهی با این نام که خودت ساخته باشی پیدا نشد.")

<<<<<<< HEAD
        new_member = await self.user_repository.get_by_username(username.strip().lower())
=======
        new_member = await self.user_repository.get_by_username(username.strip())
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
        if new_member is None:
            raise ValueError(f"کاربر {username} پیدا نشد.")

        if await self.group_member_repository.get_member(group.id, new_member.id):
            raise ValueError("این کاربر قبلاً عضو گروه است.")

        await self.group_member_repository.add(
            GroupMember(group_id=group.id, user_id=new_member.id))
        return new_member

<<<<<<< HEAD
    async def get_user_groups(self, user: User):
=======
    async def get_user_groups(self, user: "User"):
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
        """فهرست گروه‌های کاربر: (گروه، نام‌کاربری اعضا)."""

        result = []
        for group in await self.group_repository.get_by_user_id(user.id):
            members = await self.group_member_repository.get_by_group_id(group.id)
            usernames = []
            for member in members:
                member_user = await self.user_repository.get_by_id(member.user_id)
                usernames.append(member_user.username)
            result.append((group, usernames))
        return result
