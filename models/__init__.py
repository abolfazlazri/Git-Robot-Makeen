from models.database import engine
from models.base import Base

from models.user import User
from models.transaction import Transaction
from models.shared_transaction import SharedTransaction
from models.shared_transaction_item import SharedTransactionItem

def init_db():
    Base.metadata.create_all(engine)