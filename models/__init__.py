from utils.database import engine
from models.base import Base

from models.user import User
from models.transaction import Transaction
from models.shared_transaction import SharedTransaction
from models.shared_transaction_item import SharedTransactionItem


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)