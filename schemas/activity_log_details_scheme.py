from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel
import uuid

class ActivityLogDetailsBase(BaseModel):
    activity_log_id: uuid.UUID
    action: Optional[str] = None
    detail: Optional[str] = None