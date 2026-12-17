from sqlalchemy import Column, Integer, String, ForeignKey,Index
from sqlalchemy.orm import relationship
from models.base import Base

class SharedTransactionItem(Base):
    __tablename__ = 'shared_transaction_items'
    __table_args__ = (Index('ix_items_user_status','user_id','status'),)
    id = Column(Integer, primary_key=True)
    shared_transaction_id = Column(Integer, ForeignKey('shared_transactions.id'),index=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    amount = Column(Integer, default=0)
    status = Column(String, default='pending')
    shared_transaction = relationship('SharedTransaction', back_populates='items')
    user = relationship('User', back_populates='shared_transaction_items')
    transaction = relationship("Transaction", back_populates="shared_transaction_items")
