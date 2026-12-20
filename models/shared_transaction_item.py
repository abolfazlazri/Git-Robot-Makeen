from sqlalchemy import BigInteger, CheckConstraint, Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from models.base import Base

class SharedTransactionItem(Base):
    __tablename__ = 'shared_transaction_items'
    __table_args__ = (CheckConstraint('amount > 0', name='ck_shared_items_amount_positive'),)
    id = Column(Integer, primary_key=True)
    shared_transaction_id = Column(Integer, ForeignKey('shared_transactions.id'))
    user_id = Column(Integer, ForeignKey('users.id'))
    amount = Column(BigInteger, default=0)
    status = Column(String, default='pending')
    shared_transaction = relationship('SharedTransaction', back_populates='items')
    user = relationship('User', back_populates='shared_transaction_items')
