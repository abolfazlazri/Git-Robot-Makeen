from abc import abstractmethod
from repositories.base_repository import BaseRepository

class transaction_repositories(BaseRepository):

    def get_by_user_id(self, user_id):
        pass

    def get_by_date_range(self, date_range):
        pass
