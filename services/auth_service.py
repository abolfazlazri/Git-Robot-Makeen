import asyncio

from models.user import User
from repositories.implementations.user_repository import UserRepository
from utils.passwords import Passwords


class AuthService:

    def __init__(self, session):
        self.user_repository = UserRepository(session)

    async def register(self, username: str, password: str, tel_id: str, first_name: str) -> User:
        username = username.lower()

        if await self.user_repository.get_by_username(username):
            raise ValueError("این نام کاربری قبلاً ثبت شده است.")

        # هر حساب تلگرام فقط به یک کاربر وصل می‌ماند.
        await self.user_repository.unlink_tel_id(tel_id)

        user = User(
<<<<<<< HEAD
            username=username,
            password=Passwords.hash(password),
=======
            username=username.lower(),
            password=await asyncio.to_thread(hash_password, password),
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
            balance=0,
            tel_id=tel_id,
            first_name=first_name,
        )
        return await self.user_repository.add(user)

    async def login(self, username: str, password: str, tel_id: str) -> User:
<<<<<<< HEAD
        user = await self.user_repository.get_by_username(username.lower())

        if user is None or not Passwords.verify(password, user.password):
            raise ValueError("نام کاربری یا رمز عبور اشتباه است.")
=======
        user = await self.user_repository.get_by_username(username)
        if user is None or not await asyncio.to_thread(verify_password, password, user.password):
            raise ValueError("نام کاربری یا رمز عبور اشتباه است.")

        if not user.password.startswith(PREFIX):
            user.password = await asyncio.to_thread(hash_password, password)
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f

        await self.user_repository.unlink_tel_id(tel_id)
        user.tel_id = tel_id
        return user

    async def logout(self, tel_id: str) -> None:
        await self.user_repository.unlink_tel_id(tel_id)
