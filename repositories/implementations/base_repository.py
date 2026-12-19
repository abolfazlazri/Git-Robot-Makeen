from sqlalchemy import select
from repositories.interfaces.irepository import IRepository


class BaseRepository(IRepository):
    def __init__(self, session, model):
        self.session = session
        self.model = model

    async def add(self, obj):
        self.session.add(obj)
        await self.session.flush()
        return obj

    async def get_by_id(self, obj_id: int):
        stmt = select(self.model).where(self.model.id == obj_id)
        return await self.session.scalar(stmt)

    async def get_all(self):
        return list((await self.session.scalars(select(self.model))).all())

    async def update(self, obj, **kwargs):
        return await self.session.merge(obj)
