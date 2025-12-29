from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from .database import Base

class Promise(Base):
    __tablename__ = "promises"

    id = Column(Integer, primary_key=True, index=True)
    text = Column(String, index=True)
    citation = Column(String, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
