import uuid
from sqlalchemy import UUID, Column, DateTime, ForeignKey, func, String, Integer
from sqlalchemy.orm import DeclarativeBase
from app.sqlalchemy_models.base import Base


class Frequency(Base):
    __tablename__ = "frequency"

    user_ip = Column(String, primary_key=True, nullable=False, index=True)
    click_counter = Column(Integer, nullable=False, default=0)
    window_start_at = Column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
