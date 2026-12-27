from sqlalchemy import Column, Integer, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from utils.date_utils import DateUtils
from models.base import Base

class SharedTransaction(Base):
    __tablename__ = 'shared_transactions'
    id = Column(Integer, primary_key=True)
    transaction_id = Column(Integer, ForeignKey('transactions.id'), unique=True, nullable=False)
    created_at = Column(DateTime, default=DateUtils.now)
    transaction = relationship('Transaction', back_populates='shared_transaction')
    items = relationship('SharedTransactionItem', back_populates='shared_transaction')
