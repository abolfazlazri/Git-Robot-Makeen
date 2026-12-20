from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from config.settings import DATABASE_URL
from models.base import Base
import models  # noqa: F401  (ثبت همه مدل‌ها)

engine = create_async_engine(DATABASE_URL, echo=False)

SessionLocal = async_sessionmaker(bind=engine, expire_on_commit=False)


async def create_tables(application=None):
    """ساخت جدول‌هایی که هنوز وجود ندارند."""
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)
