from sqlalchemy import BigInteger, CheckConstraint, Column, Integer, String
from sqlalchemy.orm import relationship
from models.base import Base

class User(Base):
    __tablename__ = 'users'
    __table_args__ = (CheckConstraint('balance >= 0', name='users_balance_non_negative'),)
    id = Column(Integer, primary_key=True)
    tel_id = Column(String(100), unique=True, index=True)
    username = Column(String(100), unique=True)
    password = Column(String(100))
    email = Column(String(254), unique=True)
    first_name = Column(String(100))
    balance = Column(BigInteger, default=0)
    transactions = relationship('Transaction', back_populates='user')
    shared_transaction_items = relationship('SharedTransactionItem', back_populates='user')
