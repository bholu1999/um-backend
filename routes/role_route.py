from fastapi import FastAPI, Depends, HTTPException, APIRouter
from sqlalchemy.orm import Session
from controllers.role_controller import all_role, get_permissions, get_routes, role_add, role_delete, role_read, role_update
from controllers.user_controller import get_current_user
from config.db import get_db
from schemas import role_schema
import uuid


router = APIRouter()

@router.post("/add_role/")
def create_role(role: role_schema.RoleBase, current_user: str = Depends(get_current_user), db: Session = Depends(get_db)):
    db_role = role_add(db, role)
    if db_role is None:
        raise HTTPException(status_code=400, detail="Role creation failed")
    return {"status": "success", "message": "Role Created Successfully", "data": db_role}

@router.get("/role/{role_uuid}/")
def read_role(role_uuid: uuid.UUID, current_user: str = Depends(get_current_user), db: Session = Depends(get_db)):
    db_role = role_read(db, role_uuid)
    if db_role is None:
        raise HTTPException(status_code=404, detail="Role not found")
    return db_role

@router.put("/role/{role_uuid}/")
def update_role(role_uuid: uuid.UUID, user: role_schema.RoleUpdate, current_user: str = Depends(get_current_user), db: Session = Depends(get_db)):
    Updaterole = role_update(db, role_uuid, user)
    if Updaterole is None:
        raise HTTPException(status_code=404, detail="Role not updated")
    return {"status": "success", "message": "Role Updated Successfully", "data": Updaterole}

@router.delete("/role/{role_uuid}/")
def delete_role(role_uuid: uuid.UUID, current_user: str = Depends(get_current_user), db: Session = Depends(get_db)):
    Deluser = role_delete(db, role_uuid)
    if Deluser is None:
        raise HTTPException(status_code=404, detail="Role Not Deleted")
    return Deluser

@router.get("/access_route/")
def get_access_routes(current_user: str = Depends(get_current_user), db: Session = Depends(get_db)):
    access_routes = get_routes(db)
    if access_routes is None:
        raise HTTPException(status_code=404, detail="Access Route not found")
    return access_routes


@router.get("/permissions/")
def get_all_permissions(current_user: str = Depends(get_current_user), db: Session = Depends(get_db)):
    access_routes = get_permissions(db)
    if access_routes is None:
        raise HTTPException(status_code=404, detail="Access Route not found")
    return access_routes

@router.get("/allroles/")
def get_all_role(current_user: str = Depends(get_current_user), db: Session = Depends(get_db)):
    all_roles = all_role(db)
    if all_roles is None:
        raise HTTPException(status_code=404, detail="Role not found")
    return all_roles
