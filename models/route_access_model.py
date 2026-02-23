from sqlalchemy import Column, String, DateTime, Integer
from config.db import Base 
from sqlalchemy.dialects.postgresql import UUID
import uuid
from sqlalchemy.sql import func

class RouteAccess(Base):
    __tablename__ = "route_access"

    id = Column(Integer, primary_key=True, index=True)
    route_name = Column(String, index=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    access = Column(String, index=True)