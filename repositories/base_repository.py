from abc import ABC, abstractmethod

class BaseRepository(ABC):

    @abstractmethod
    def create_user(self, data):
        pass

    @abstractmethod
    def get_by_id(self, item_id):
        pass

    @abstractmethod
    def update(self, item_id, data):
        pass
