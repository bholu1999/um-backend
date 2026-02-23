from pydantic import BaseModel
import uuid

class RoleBase(BaseModel):
    role_name: str
    access_routes: list[str]
    permissions: list[str]
    role_created_by: str

class Role(RoleBase):
    id: uuid.UUID

class RoleUpdate(BaseModel):
    role_name: str
    access_routes: list[str]
    permissions: list[str]

    class Config:
        orm_mode = True
