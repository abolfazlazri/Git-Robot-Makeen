from sqlalchemy import Column, Integer, String, ForeignKey, Boolean,Index
from sqlalchemy.orm import relationship
from sqlalchemy import DateTime
from datetime import datetime
from models.base import Base

class Transaction(Base):
    __tablename__ = 'transactions'
    __table_args__ =(Index('ix_transactions_user_date','user_id','created_at'),)
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    category_name = Column(String(100))
    transaction_type = Column(String(100))
    amount = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.now)
    is_shared = Column(Boolean, default=False)
    user = relationship('User', back_populates='transactions')
    shared_transaction = relationship('SharedTransaction', back_populates='transaction', uselist=False)
    shared_transaction_items = relationship("SharedTransactionItem", back_populates="transaction")
