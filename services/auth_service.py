from models.user import User
from repositories.implementations.user_repository import UserRepository


class AuthService:


    # TODO: Retrieve the session from the database
    def __init__(self, session):
        self.user_repository = UserRepository(session)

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
            if user.password == password:
                return user

            else:
                return "invalid password"

        else:
            new_user = User(
                username = username,
                password = password,
                balance = balance,
                tel_id = tel_id,
                first_name = first_name
            )
            await self.user_repository.add(new_user)

            return new_user