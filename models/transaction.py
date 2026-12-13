from sqlalchemy import  Column, Integer, String , ForeignKey,Boolean
from sqlalchemy.orm import relationship 
from sqlalchemy import DateTime
from datetime import datetime
from models.database import base
class Transaction(base):
    __tablename__= 'Transaction'
    id = Column(Integer,primary_key=True) 
    user_id = Column(Integer, ForeignKey("users.id"))
    categore_name = Column(String(100))
    Transaction_yype = Column(String(100))
    amount = Column(Integer,default=0)
    created_at = Column(DateTime, default=datetime.now)
    is_sharing = Column(Boolean,default=False)
    User = relationship('User', back_populates='transactions')
    shared_Transation = relationship(
        'sharedTransation'
        ,back_populates='Transactions'
        ,uselist= False
        )