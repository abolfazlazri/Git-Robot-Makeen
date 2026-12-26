from models.user import User
from repositories.implementations.user_repository import UserRepository
from utils.passwords import Passwords


class AuthService:

    def __init__(self, session):
        self.user_repository = UserRepository(session)

<<<<<<< HEAD
    async def register(
            self,
            username: str,
            password: str,
            tel_id: str,
            first_name: str
    ) -> User:

=======
    async def register(self, username: str, password: str, email: str, tel_id: str, first_name: str) -> User:
>>>>>>> origin/main
        username = username.lower()

        if await self.user_repository.get_by_username(username):
            raise ValueError("این نام کاربری قبلاً ثبت شده است.")

<<<<<<< HEAD
        await self.user_repository.unlink_tel_id(tel_id)

        user = User(
            username = username,
            password = Passwords.hash(password),
            balance = 0,
            tel_id = tel_id,
            first_name = first_name,
=======
        await self.check_email_is_free(email)

        # هر حساب تلگرام فقط به یک کاربر وصل می‌ماند.
        await self.user_repository.unlink_tel_id(tel_id)

        user = User(
            username=username,
            password=Passwords.hash(password),
            email=email.lower(),
            balance=0,
            tel_id=tel_id,
            first_name=first_name,
>>>>>>> origin/main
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
        """هر ایمیل فقط برای یک حساب ثبت می‌شود."""

        if await self.user_repository.get_by_email(email.lower()):
            raise ValueError("این ایمیل قبلاً ثبت شده است.")

    async def check_recovery_email(self, username: str, email: str) -> User:
        """ایمیل واردشده باید با ایمیل ثبت‌شده‌ی همین نام کاربری یکی باشد."""

        user = await self.user_repository.get_by_username(username.lower())

        if user is None or user.email != email.lower():
            raise ValueError("نام کاربری یا ایمیل اشتباه است.")

        return user

    async def reset_password(self, username: str, email: str, new_password: str) -> None:
        """رمز جدید را هش می‌کند و ذخیره می‌کند."""

        user = await self.check_recovery_email(username, email)
        user.password = Passwords.hash(new_password)
        # بعد از تغییر رمز، حساب از تلگرام قبلی خارج می‌شود و باید دوباره وارد شد.
        user.tel_id = None
        await self.user_repository.update(user)
