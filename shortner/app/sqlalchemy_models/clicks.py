from datetime import timezone
import uuid
from sqlalchemy import UUID, Column, DateTime, ForeignKey, func
from app.sqlalchemy_models.base import Base


class Clicks(Base):
    __tablename__ = "clicks"

    id = Column(
        UUID(as_uuid=True), primary_key=True, nullable=False, default=uuid.uuid4
    )
    short_url_id = Column(UUID(as_uuid=True), ForeignKey("urls.id"), nullable=False)
    clicked_at = Column(DateTime(timezone=True), server_default=func.now())
