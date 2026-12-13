from sqlalchemy import Column,INTEGER,ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy import DateTime
from datetime import datetime
from models.database import base
class sharedTransation(base):
    __tablename__ = 'sharingExpenses'
    id = Column(INTEGER,primary_key= True)
    Transaction_id = Column(INTEGER,ForeignKey('Transaction.id'),unique=True)
    created_ad = Column(DateTime,default= datetime.now)
    Transactions = relationship('Transaction',back_populates='shared_Transation')
    sharedTransationItem = relationship('sharedTransationItem',back_populates='sharedTransation')