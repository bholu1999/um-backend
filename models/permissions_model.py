from sqlalchemy import Column, String, DateTime, Integer
from config.db import Base 
from sqlalchemy.dialects.postgresql import UUID
import uuid
from sqlalchemy.sql import func

class Permissions(Base):
    __tablename__ = "permissions"

    id = Column(Integer, primary_key=True, index=True)
    permissions = Column(String, index=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())