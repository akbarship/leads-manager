from sqlalchemy import Column, Integer, String
from .base import Base

class Lead(Base):
    __tablename__ = "leads"

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    telephone = Column(String(13))
    course = Column(String(250))
