from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from models.base import Base

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    tel_id = Column(String(100),index=True)
    username = Column(String(100), index= True)
    password = Column(String(100))
    first_name = Column(String(100))
    balance = Column(Integer, default=0)
    transactions = relationship('Transaction', back_populates='user')
    shared_transaction_items = relationship('SharedTransactionItem', back_populates='user')
