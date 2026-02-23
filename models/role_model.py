from sqlalchemy import JSON, Column, String, DateTime
from config.db import Base 
from sqlalchemy.dialects.postgresql import UUID
import uuid
from sqlalchemy.sql import func

class Role(Base):
    __tablename__ = "roles"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    role_name = Column(String, index=True)
    access_routes = Column(JSON, nullable=True)
    permissions = Column(JSON, nullable=True)
    role_name = Column(String, index=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    role_created_by = Column(String, index=True)
