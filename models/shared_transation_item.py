from sqlalchemy import Column,INTEGER,String,ForeignKey
from sqlalchemy.orm import relationship
from models.database import base 
class sharedTransationItem(base):
    __tablename__ ='expensesSharing'
    id = Column(INTEGER,primary_key=True)
    sharedTransation_id = Column(INTEGER,ForeignKey('sharingExpenses.id'))
    user_id = Column(INTEGER,ForeignKey('users.id'))
    amount =Column(INTEGER,default=0)
    Status = Column(String,default= 'pending')
    sharedTransation = relationship('sharedTransation',back_populates='sharedTransationItem')
    User = relationship('User',back_populates='sharedTransationItem')