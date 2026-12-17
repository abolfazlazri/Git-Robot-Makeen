import asyncio

import models  # noqa: F401  (ثبت همه مدل‌ها)
from models.base import Base
from utils.database import engine


async def create_tables(application=None):
    """ساخت جدول‌هایی که هنوز وجود ندارند."""
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)


if __name__ == "__main__":
    asyncio.run(create_tables())
    print("Tables are ready.")
