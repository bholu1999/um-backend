from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel
import uuid

class ActivityLogBase(BaseModel):
    user_id: uuid.UUID
    ip_address: Optional[str] = None