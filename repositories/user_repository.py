from repositories.base_repository import BaseRepository
from abc import abstractmethod

class UserRepository(BaseRepository):

    @abstractmethod
    def get_by_username(self, username):
        pass
