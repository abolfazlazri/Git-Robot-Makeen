from database import engine, base

from user import User
from transaction import Transaction
from shared_transation import sharedTransation
from shared_transation_item import sharedTransationItem

base.metadata.create_all(engine)