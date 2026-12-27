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
            email: str,
            tel_id: str,
            first_name: str
    ) -> User:

        username = username.lower()

        if await self.user_repository.get_by_username(username):
            raise ValueError("این نام کاربری قبلاً ثبت شده است.")

        await self.check_email_is_free(email)
        await self.user_repository.unlink_tel_id(tel_id)

        user = User(
            username=username,
            password=Passwords.hash(password),
            email=email.lower(),
            balance=0,
            tel_id=tel_id,
            first_name=first_name,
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

    async def check_email_is_free(self, email: str) -> None:

        if await self.user_repository.get_by_email(email.lower()):
            raise ValueError("این ایمیل قبلاً ثبت شده است.")

<<<<<<< HEAD
    async def check_recovery_email(
            self, username: str, email: str
    ) -> User:
        """ایمیل واردشده باید با ایمیل ثبت‌شده همین نام کاربری یکی باشد."""
=======
    async def check_recovery_email(self, username: str, email: str) -> User:
>>>>>>> origin/main

        user = await self.user_repository.get_by_username(username.lower())

        if user is None or user.email != email.lower():
            raise ValueError("نام کاربری یا ایمیل اشتباه است.")

        return user

<<<<<<< HEAD
    async def reset_password(
            self, username: str, email: str, new_password: str
    ) -> None:
        """رمز جدید را هش می‌کند و ذخیره می‌کند."""
=======
    async def reset_password(self, username: str, email: str, new_password: str) -> None:
>>>>>>> origin/main

        user = await self.check_recovery_email(username, email)
        user.password = Passwords.hash(new_password)
        user.tel_id = None

        await self.user_repository.update(user)