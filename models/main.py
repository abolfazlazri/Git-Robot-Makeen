from models.database import engine, base

from models.user import User
from models.transaction import Transaction
from models.shared_transation import sharedTransation
from models.shared_transation_item import sharedTransationItem

base.metadata.create_all(engine)