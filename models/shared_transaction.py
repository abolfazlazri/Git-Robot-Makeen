from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy import DateTime
<<<<<<< HEAD
from utils.date_utils import DateUtils
=======
from utils.time_helper import TimeHelper
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
from models.base import Base

class SharedTransaction(Base):
    __tablename__ = 'shared_transactions'
    id = Column(Integer, primary_key=True)
    transaction_id = Column(Integer, ForeignKey('transactions.id'), unique=True)
<<<<<<< HEAD
    created_at = Column(DateTime, default=DateUtils.now)
=======
    created_at = Column(DateTime, default=TimeHelper.now)
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
    transaction = relationship('Transaction', back_populates='shared_transaction')
    items = relationship('SharedTransactionItem', back_populates='shared_transaction')
