from models.user import User
from repositories.implementations.user_repository import UserRepository
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError, InvalidHashError


class AuthService:

    def __init__(self, session):
        self.user_repository = UserRepository(session)
        self.password_hasher = PasswordHasher()

    async def authenticate(
            self,
            username: str,
            password: str,
            tel_id: str,
            first_name: str,
            balance: float = 0
            ):

        user = await self.user_repository.get_by_username(username)

        if user:
            try:
                self.password_hasher.verify(user.password, password)
                return user

            except VerifyMismatchError:
                raise ValueError("Invalid password")

            except InvalidHashError:
                raise ValueError("Stored password hash is invalid")

        else:
            hashed_password = self.password_hasher.hash(password)

            new_user = User(
                username = username,
                password = hashed_password,
                balance = balance,
                tel_id = tel_id,
                first_name = first_name
            )
            await self.user_repository.add(new_user)

            return new_user