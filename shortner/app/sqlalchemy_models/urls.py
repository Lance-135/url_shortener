import uuid
from sqlalchemy import UUID, Column, String, DateTime, func
from sqlalchemy.orm import DeclarativeBase
from app.sqlalchemy_models.base import Base


class Urls(Base):
    __tablename__ = "urls"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_ip = Column(String, nullable=False, index=True)
    actual_url = Column(String, nullable=False, index=True)
    alias_url = Column(String, nullable=False, index=True)
    created_at = Column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
