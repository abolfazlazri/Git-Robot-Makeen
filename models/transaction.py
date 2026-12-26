from sqlalchemy import BigInteger, CheckConstraint, Column, Integer, String, ForeignKey, Boolean, DateTime
from sqlalchemy.orm import relationship
from utils.date_utils import DateUtils
from models.base import Base

class Transaction(Base):
    __tablename__ = 'transactions'
    __table_args__ = (CheckConstraint('amount > 0', name='transactions_amount_positive'),)
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    category_name = Column(String(100))
    transaction_type = Column(String(100))
    amount = Column(BigInteger, nullable=False)
    created_at = Column(DateTime, default=DateUtils.now)
    is_shared = Column(Boolean, default=False)
    description = Column(String(250))
    user = relationship('User', back_populates='transactions')
    shared_transaction = relationship('SharedTransaction', back_populates='transaction', uselist=False)
