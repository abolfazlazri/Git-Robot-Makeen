from abc import ABC, abstractmethod
from sqlalchemy import select


class BaseRepository(ABC):
    def __init__(self, session, model):
        self.session = session
        self.model = model

    async def add(self, obj):
        self.session.add(obj)
        self.session.flush()
        return obj

    async def get_by_id(self, obj_id: int):
        stmt = select(self.model).where(self.model.id == obj_id)
        return await self.session.scalar(stmt)

    async def update(self, obj, **kwargs):
        return await self.session.merge(obj)
