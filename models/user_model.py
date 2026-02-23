from sqlalchemy import Boolean, Column, Integer, String, DateTime, BIGINT
from config.db import Base 
from sqlalchemy.dialects.postgresql import UUID
import uuid
from sqlalchemy.sql import func

class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    first_name = Column(String, index=True)
    middle_name = Column(String, index=True)
    last_name = Column(String, index=True)
    email = Column(String, index=True)
    password = Column(String, index=True)
    is_active = Column(Boolean, default=False)
    last_login = Column(DateTime, nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    display_name = Column(String, nullable=True)
    organisation = Column(String, nullable=True)
    department = Column(String, nullable=True)
    job_title = Column(String, nullable=True)
    mobile = Column(BIGINT, nullable=True)
    work_phone = Column(BIGINT, nullable=True)
    address = Column(String, nullable=True)
    pin_code = Column(Integer, nullable=True)
    expiration_time = Column(DateTime, nullable=True)