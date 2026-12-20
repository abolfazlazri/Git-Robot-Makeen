from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from models.base import Base
<<<<<<< HEAD
from utils.date_utils import DateUtils
=======
from utils.time_helper import TimeHelper
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f


class Group(Base):
    __tablename__ = 'groups'
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    owner_id = Column(Integer, ForeignKey('users.id'), nullable=False)
<<<<<<< HEAD
    created_at = Column(DateTime, default=DateUtils.now)
=======
    created_at = Column(DateTime, default=TimeHelper.now)
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
    owner = relationship('User')
    members = relationship('GroupMember', back_populates='group')
