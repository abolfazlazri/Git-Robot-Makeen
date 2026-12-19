from abc import ABC, abstractmethod

class IRepository(ABC):

    @abstractmethod
    async def add(self, obj):
        pass

    @abstractmethod
    async def get_by_id(self, obj_id: int):
        pass

    @abstractmethod
    async def update(self, obj, **kwargs):
        pass
    