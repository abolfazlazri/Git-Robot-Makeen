from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy import DateTime
from utils.time_helper import TimeHelper
from models.base import Base

class SharedTransaction(Base):
    __tablename__ = 'shared_transactions'
    id = Column(Integer, primary_key=True)
    transaction_id = Column(Integer, ForeignKey('transactions.id'), unique=True)
    created_at = Column(DateTime, default=TimeHelper.now)
    transaction = relationship('Transaction', back_populates='shared_transaction')
    items = relationship('SharedTransactionItem', back_populates='shared_transaction')
