from models.user import User
from repositories.implementations.user_repository import UserRepository
from utils.passwords import Passwords


class AuthService:

    def __init__(self, session):
        self.user_repository = UserRepository(session)

    async def register(
            self,
            username: str,
            password: str,
            tel_id: str,
            first_name: str
    ) -> User:

        username = username.lower()

        if await self.user_repository.get_by_username(username):
            raise ValueError("این نام کاربری قبلاً ثبت شده است.")

        await self.user_repository.unlink_tel_id(tel_id)

        user = User(
            username = username,
            password = Passwords.hash(password),
            balance = 0,
            tel_id = tel_id,
            first_name = first_name,
        )

        return await self.user_repository.add(user)


    async def login(
            self,
            username: str,
            password: str,
            tel_id: str
    ) -> User:

        user = await self.user_repository.get_by_username(username.lower())

        if user is None or not Passwords.verify(password, user.password):
            raise ValueError("نام کاربری یا رمز عبور اشتباه است.")

        await self.user_repository.unlink_tel_id(tel_id)
        user.tel_id = tel_id

        return user


    async def logout(self, tel_id: str) -> None:
        await self.user_repository.unlink_tel_id(tel_id)
