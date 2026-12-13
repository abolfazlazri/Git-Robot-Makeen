from sqlalchemy import  Column, Integer, String
from sqlalchemy.orm import relationship
from models.database import base
class User(base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    tel_id = Column(String(100))
    username = Column(String(100))
    password = Column(String(100))
    first_name = Column(String(100))
    balance = Column(Integer, default=0)
    Transactions = relationship('Transaction',back_populates='User')
    sharedTransationItem = relationship('sharedTransationItem',back_populates='User')
    
