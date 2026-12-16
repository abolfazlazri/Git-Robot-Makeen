from models.user import User
from repositories.implementations.user_repository import UserRepository


class AuthService:

<<<<<<< HEAD

    # TODO: Retrieve the session from the database
    def __init__(self, session):
        self.user_repository = UserRepository(session)

    def authenticate(
=======
    def __init__(self, session):
        self.user_repository = UserRepository(session)

    async def authenticate(
>>>>>>> services
            self,
            username: str,
            password: str,
            tel_id: str,
            first_name: str,
            balance: float = 0
            ):

<<<<<<< HEAD
        user = self.user_repository.get_by_username(username)
=======
        user = await self.user_repository.get_by_username(username)
>>>>>>> services

        if user:
            if user.password == password:
                return user

            else:
<<<<<<< HEAD
                return "invalid password"

        else:
            new_user = User(
                username,
                password,
                balance,
                tel_id,
                first_name
            )
            self.user_repository.add(new_user)
=======
                raise ValueError("Invalid password")
        else:
            new_user = User(
                username = username,
                password = password,
                balance = balance,
                tel_id = tel_id,
                first_name = first_name
            )
            await self.user_repository.add(new_user)
>>>>>>> services

            return new_user