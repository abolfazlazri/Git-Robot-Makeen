from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy import DateTime
from datetime import datetime
from models.base import Base

class SharedTransaction(Base):
    __tablename__ = 'shared_transactions'
    id = Column(Integer, primary_key=True)
    transaction_id = Column(Integer, ForeignKey('transactions.id'), unique=True)
    created_at = Column(DateTime, default=datetime.now)
    transaction = relationship('Transaction', back_populates='shared_transaction')
    items = relationship('SharedTransactionItem', back_populates='shared_transaction')
