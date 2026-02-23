from fastapi import FastAPI, Depends, HTTPException, APIRouter
from sqlalchemy.orm import Session
from controllers.user_controller import all_activity_log, all_user_role_with_expire, all_users, all_users_status, assign_role_expire_date, change_password, get_current_user, one_user_read, user_activity_log, user_add, user_login, user_read, user_role_delete, user_update, user_delete, userstatus, user_activity_log_details, all_activity_log_details
from config.db import get_db
from schemas import user_schema
from schemas import activity_log_scheme, activity_log_details_scheme
from models.user_model import User
from models.activity_log_model import ActivityLog
import uuid

router = APIRouter()

@router.post("/add_user/")
def create_user(user: user_schema.UserBase, db: Session = Depends(get_db)):
    db_user = user_add(db, user)
    if db_user is None:
        raise HTTPException(status_code=400, detail="User creation failed")
    return {"status": "success", "message": "User Created Successfully", "data": db_user}

@router.get("/user/{username}/")
def read_user(username: str, current_user: str = Depends(get_current_user), db: Session = Depends(get_db)):
    db_user = user_read(db, username)
    if db_user is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return db_user

@router.post("/login/", response_model=user_schema.Token)
def Login_user(user: user_schema.UserLogin, db: Session = Depends(get_db)):
    userData = user_login(db, user)
    if userData is None:
        raise HTTPException(status_code=400, detail="Login failed")
    return userData

@router.get("/me/")
def read_users_me(current_user: str = Depends(get_current_user)):
    return current_user

@router.put("/user/{user_uuid}/")
def update_user(user_uuid: uuid.UUID, user: user_schema.UserUpdate, current_user: str = Depends(get_current_user), db: Session = Depends(get_db)):
    Updateuser = user_update(db, user_uuid, user)
    if Updateuser is None:
        raise HTTPException(status_code=404, detail="User not updated")
    return {"status": "success", "message": "User Updated Successfully", "data": Updateuser}

@router.delete("/user/{user_uuid}/")
def delete_user(user_uuid: uuid.UUID, current_user: str = Depends(get_current_user), db: Session = Depends(get_db)):
    Deluser = user_delete(db, user_uuid)
    if Deluser is None:
        raise HTTPException(status_code=404, detail="User Not Deleted")
    return Deluser

@router.get("/allusers/")
def get_all_users(current_user: str = Depends(get_current_user), db: Session = Depends(get_db)):
    all_user = all_users(db)
    if all_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return all_user

@router.get("/oneuser/{user_uuid}/")
def read_one_user(user_uuid: uuid.UUID, current_user: str = Depends(get_current_user), db: Session = Depends(get_db)):
    one_user = one_user_read(db, user_uuid)
    if one_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return one_user

@router.get("/alluserstatus/")
def get_all_users_status(current_user: str = Depends(get_current_user), db: Session = Depends(get_db)):
    all_users_sts = all_users_status(db)
    if all_users_sts is None:
        raise HTTPException(status_code=404, detail="Users not found")
    return all_users_sts

@router.put("/userstatus_update/")
def userstatus_update(updates: dict[str, bool], db: Session = Depends(get_db)):
    return userstatus(db, updates)

@router.post("/assign_role_with_expire_date/")
def assign_role_expire(role_data: user_schema.UserRoleRequest, db: Session = Depends(get_db)):
    return assign_role_expire_date(db, role_data)

@router.get("/alluser_role_with_expire/")
def get_all_user_role_with_expire(current_user: str = Depends(get_current_user), db: Session = Depends(get_db)):
    all_user = all_user_role_with_expire(db)
    if all_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return all_user

@router.delete("/assign_user_role/{user_role_uuid}/")
def delete_user_role(user_role_uuid: uuid.UUID, current_user: str = Depends(get_current_user), db: Session = Depends(get_db)):
    Del_user_role = user_role_delete(db, user_role_uuid)
    if Del_user_role is None:
        raise HTTPException(status_code=404, detail="User Role Not Deleted")
    return Del_user_role

@router.post("/change_password/")
def change_user_password(user_passwords: user_schema.ChangePasswordRequest, db: Session = Depends(get_db)):
    return change_password(db, user_passwords)

@router.post("/add_user_activity_log/")
def create_user_activity_log(activity_log: activity_log_scheme.ActivityLogBase, db: Session = Depends(get_db)):
    db_user_activity = user_activity_log(db, activity_log)
    if db_user_activity is None:
        raise HTTPException(status_code=400, detail="User Activity logging failed")
    return {"status": "success", "message": "User Activity logging Successfully", "data": db_user_activity}

@router.get("/all_activity_log/")
def get_all_activity_log(current_user: str = Depends(get_current_user), db: Session = Depends(get_db)):
    all_activity = all_activity_log(db)
    if all_activity is None:
        raise HTTPException(status_code=404, detail="activity log not found")
    return all_activity

@router.post("/add_user_activity_log_details/")
def create_user_activity_log_details(activity_log_details: activity_log_details_scheme.ActivityLogDetailsBase, db: Session = Depends(get_db)):
    db_user_activity_details = user_activity_log_details(db, activity_log_details)
    if db_user_activity_details is None:
        raise HTTPException(status_code=400, detail="User Activity Detail logging failed")
    return {"status": "success", "message": "User Activity Detail logging Successfully", "data": db_user_activity_details}

@router.get("/all_activity_log_details/")
def get_all_activity_log_details(current_user: str = Depends(get_current_user), db: Session = Depends(get_db)):
    all_user = all_activity_log_details(db)
    if all_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return all_user