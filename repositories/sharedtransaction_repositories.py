from abc import abstractmethod
from repositories.base_repository import BaseRepository

class SharedTransactionRepository(BaseRepository):

    def get_by_transaction_id(self, transaction_id):
        pass

    def get_by_user_id(self, user_id):
        pass

    def update(self):
        pass
