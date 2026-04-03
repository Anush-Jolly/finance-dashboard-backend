from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey, Boolean
from app.database import Base

class Record(Base):
    __tablename__ = "records"

    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Float, nullable=False)
    type = Column(String(10))  # income / expense
    category = Column(String(50))
    date = Column(Date)
    notes = Column(String(255))
    user_id = Column(Integer, ForeignKey("users.id"))
    is_active = Column(Boolean, default=True)