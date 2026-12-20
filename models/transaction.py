from sqlalchemy import BigInteger, CheckConstraint, Column, Integer, String, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy import DateTime
<<<<<<< HEAD
from utils.date_utils import DateUtils
=======
from utils.time_helper import TimeHelper
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
from models.base import Base

class Transaction(Base):
    __tablename__ = 'transactions'
    __table_args__ = (CheckConstraint('amount > 0', name='ck_transactions_amount_positive'),)
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    category_name = Column(String(100))
    transaction_type = Column(String(100))
    amount = Column(BigInteger, default=0)
<<<<<<< HEAD
    created_at = Column(DateTime, default=DateUtils.now)
=======
    created_at = Column(DateTime, default=TimeHelper.now)
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
    is_shared = Column(Boolean, default=False)
    description = Column(String(250))
    user = relationship('User', back_populates='transactions')
    shared_transaction = relationship('SharedTransaction', back_populates='transaction', uselist=False)
