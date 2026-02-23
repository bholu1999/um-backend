from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from models.role_model import Role
from models.permissions_model import Permissions
from models.route_access_model import RouteAccess
from schemas import role_schema
import uuid

def role_add(db: Session, role: role_schema.RoleBase):
    db_role = Role(role_name=role.role_name, access_routes=role.access_routes, permissions=role.permissions, role_created_by=role.role_created_by)
    db.add(db_role)
    db.commit()
    db.refresh(db_role)
    return db_role

def role_read(db: Session, role_uuid: uuid.UUID):
    return db.query(Role).filter(Role.id == role_uuid).first()

def role_update(db: Session, role_uuid: uuid.UUID, role: role_schema.RoleUpdate):
    roledata = db.query(Role).filter(Role.id == role_uuid).first()

    if not roledata:
        raise HTTPException(status_code=404, detail="Role not found")
    
    roledata.role_name = role.role_name
    roledata.access_routes = role.access_routes
    roledata.permissions = role.permissions
    db.commit()
    db.refresh(roledata)
    return roledata

def role_delete(db: Session, role_uuid: uuid.UUID):
    roleDelete = db.query(Role).filter(Role.id == role_uuid).first()
    if not roleDelete:
        raise HTTPException(status_code=404, detail="Role Not Deleted")
    
    db.delete(roleDelete)
    db.commit()
    return {"detail": "Role Deleted"}

def get_routes(db: Session):
    return db.query(RouteAccess).all()

def get_permissions(db: Session):
    return db.query(Permissions).all()

def all_role(db: Session):
    return db.query(Role).all()