from sqlalchemy import  Column, String, DateTime
from config.db import Base 
from sqlalchemy.dialects.postgresql import UUID
import uuid
from sqlalchemy.sql import func

class ActivityLogDetails(Base):
    __tablename__ = "activity_log_details"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    activity_log_id = Column(UUID(as_uuid=True), default=uuid.uuid4)
    action = Column(String, index=True)
    detail = Column(String, index=True)
    performed_at = Column(DateTime, nullable=True)