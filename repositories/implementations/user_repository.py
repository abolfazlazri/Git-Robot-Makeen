
from sqlalchemy import select

from models.user import User
from repositories.interfaces.user_repository_interface import (
    UserRepositoryInterface
)


class UserRepository(UserRepositoryInterface):

    def __init__(self, session):
        self.session = session

    def add(self, user: User) -> User:
        self.session.add(user)
        self.session.flush()
        return user

    def get_by_id(self, user_id: int) -> User | None:
        stmt = select(User).where(User.id == user_id)
        return self.session.scalar(stmt)

    def get_by_tel_id(self, tel_id: str) -> User | None:
        stmt = select(User).where(User.tel_id == tel_id)
        return self.session.scalar(stmt)

    def get_by_username(self, username: str) -> User | None:
        stmt = select(User).where(User.username == username)
        return self.session.scalar(stmt)

    def update(self, user: User) -> User:
        return self.session.merge(user)
