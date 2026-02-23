from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel
import uuid

class UserBase(BaseModel):
    first_name: str
    middle_name: Optional[str] = None
    last_name: Optional[str] = None
    email:str
    password:str
    role_ids: Optional[List[str]] = None
    expiration_time: Optional[datetime] = None

class UserLogin(BaseModel):
    email: str
    password:str
    last_login: datetime = None

class User(UserBase):
    id: uuid.UUID

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: str

class UserUpdate(BaseModel):
    first_name: str
    last_name: str
    middle_name:str
    role_ids: Optional[List[str]] = None
    display_name: Optional[str] = None
    organisation: Optional[str] = None
    department: Optional[str] = None
    job_title: Optional[str] = None
    mobile: Optional[int] = None
    work_phone: Optional[int] = None
    address: Optional[str] = None
    pin_code: Optional[int] = None

class UserRoleRequest(BaseModel):
    role_ids: List[str]
    user_ids: List[str]
    expiration_time: str

class ChangePasswordRequest(BaseModel):
    current_password: str
    new_password: str
    user_id: uuid.UUID

    class Config:
        orm_mode = True
