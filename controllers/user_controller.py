from datetime import datetime, timedelta
from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from models.user_model import User
from models.user_role_model import UserRole
from models.role_model import Role
from models.activity_log_model import ActivityLog
from models.activity_log_details_model import ActivityLogDetails
from schemas import user_schema
from schemas import activity_log_scheme, activity_log_details_scheme
from passlib.context import CryptContext
from config.jwt import create_access_token, verify_token
import os
from dotenv import load_dotenv
from fastapi.security import OAuth2PasswordBearer
import uuid

ACCESS_TOKEN_EXPIRE_MINUTES = 480
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

def user_add(db: Session, user: user_schema.UserBase):
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email Already Exists")

    hashed_password = pwd_context.hash(user.password)
    db_user = User(first_name=user.first_name, middle_name=user.middle_name, last_name=user.last_name, email=user.email, expiration_time=user.expiration_time, password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    if user.role_ids is not None:
        for role_id in user.role_ids:
            user_role = UserRole(user_id=db_user.id, role_id=role_id)
            db.add(user_role)

    db.commit()

    return db_user

def user_read(db: Session, username: str):
    userss = (
        db.query(User, Role)
        .join(UserRole, User.id == UserRole.user_id)
        .join(Role, Role.id == UserRole.role_id)
        .filter(User.email == username)
        .all()
    )
    users_with_roles = []
    for user, role in userss:
        users_with_roles.append({
            'user_id': user.id,
            'first_name': user.first_name,
            'middle_name': user.middle_name,
            'last_name': user.last_name,
            'is_active': user.is_active,
            'email': user.email,
            'last_login': user.last_login,
            'role_id': role.id,
            'role_name': role.role_name,
            'access_routes': role.access_routes,
            'permissions': role.permissions,
            'role_created_by': role.role_created_by
        })
    return users_with_roles

def user_login(db: Session, user: user_schema.UserLogin):
    userData = db.query(User).filter(User.email == user.email, User.is_active == True).first()
    if not userData or not pwd_context.verify(user.password, userData.password):
        raise HTTPException(status_code=400, detail="Incorrect username & password or User is Disabled")
    
    userData.last_login = datetime.utcnow()
    db.commit()

    access_token_expires = timedelta(minutes = ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(data={"user": user.email}, expires_delta=access_token_expires)
    return {"access_token": access_token, "token_type": "bearer"}

def get_current_user(token: str = Depends(oauth2_scheme)):
    payload = verify_token(token)
    if payload is None:
        raise HTTPException(
            status_code = 401,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return payload

def user_update(db: Session, user_uuid: uuid.UUID, user: user_schema.UserUpdate):
    userdata = db.query(User).filter(User.id == user_uuid).first()

    if not userdata:
        raise HTTPException(status_code=404, detail="User not found")
    
    userdata.first_name = user.first_name
    userdata.last_name = user.last_name
    userdata.middle_name = user.middle_name
    userdata.display_name = user.display_name
    userdata.organisation = user.organisation
    userdata.department = user.department
    userdata.job_title = user.job_title
    userdata.mobile = user.mobile
    userdata.work_phone = user.work_phone
    userdata.address = user.address
    userdata.pin_code = user.pin_code
    db.commit()
    db.refresh(userdata)

    # db.query(UserRole).filter(UserRole.user_id == user_uuid).delete()

    # for role_id in user.role_ids:
    #     user_role = UserRole(user_id=user_uuid, role_id=role_id)
    #     db.add(user_role)

    db.commit()

    return userdata

def user_delete(db: Session, user_uuid: uuid.UUID):
    userDelete = db.query(User).filter(User.id == user_uuid).first()
    if not userDelete:
        raise HTTPException(status_code=404, detail="User Not Deleted")
    
    db.delete(userDelete)
    db.commit()
    return {"detail": "User Deleted"}

def all_users(db: Session):
    allUser = (
        db.query(User, Role)
        .join(UserRole, User.id == UserRole.user_id)
        .join(Role, Role.id == UserRole.role_id)
        .all()
    )
    users_with_roles = {}
    for user, role in allUser:
        if user.id not in users_with_roles:
            users_with_roles[user.id] = {
            'user_id': user.id,
            'first_name': user.first_name,
            'middle_name': user.middle_name,
            'last_name': user.last_name,
            'is_active': user.is_active,
            'email': user.email,
            'last_login': user.last_login,
            'role_created_by': role.role_created_by,
            'roles': []
            }
        users_with_roles[user.id]['roles'].append(role.role_name)
    return list(users_with_roles.values())

def one_user_read(db: Session, user_uuid: uuid.UUID):
    return db.query(User).filter(User.id == user_uuid).first()

def all_users_status(db: Session):
    return db.query(User).all() 

def userstatus(db: Session, updates: dict[str, bool]):
    for id, is_active in updates.items():
        record = db.query(User).filter(User.id == id).first()
        if not record:
            raise HTTPException(status_code=404, detail=f"Record with UUID {uuid} not found")
        record.is_active = is_active
    db.commit()
    return {"message": "Values updated successfully"}

def assign_role_expire_date(db: Session, role_data: user_schema.UserRoleRequest):
    user_ids = role_data.user_ids
    role_ids = role_data.role_ids
    expiration_time_str = role_data.expiration_time
    
    try:
        expiration_time = datetime.fromisoformat(expiration_time_str)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid expiration_time format. Use ISO 8601 format.")
    
    if not user_ids or not role_ids:
        raise HTTPException(status_code=400, detail="User IDs or Role IDs missing")

    try:
        for user_id in user_ids:
            for role_id in role_ids:
                user_role = UserRole(user_id=user_id, role_id=role_id, expiration_time=expiration_time)
                db.add(user_role)

        db.commit()
        return {"message": "Roles assigned successfully with expiration time"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

def all_user_role_with_expire(db: Session):
    allUser = (
        db.query(User, Role, UserRole.id, UserRole.expiration_time)
        .join(UserRole, User.id == UserRole.user_id)
        .join(Role, Role.id == UserRole.role_id)
        .filter(UserRole.expiration_time != None)
        .all()
    )
    
    users_with_roles = {}
    for user, role, user_role_id, expiration_time in allUser:
        if user.id not in users_with_roles:
            users_with_roles[user.id] = {
                'user_id': user.id,
                'first_name': user.first_name,
                'middle_name': user.middle_name,
                'last_name': user.last_name,
                'is_active': user.is_active,
                'email': user.email,
                'last_login': user.last_login,
                'role_created_by': role.role_created_by,
                'roles': []
            }
        
        users_with_roles[user.id]['roles'].append({
            'role_name': role.role_name,
            'user_role_id': user_role_id,
            'expiration_time': expiration_time
        })
    
    return list(users_with_roles.values())

def user_role_delete(db: Session, user_role_uuid: uuid.UUID):
    user_role_Delete = db.query(UserRole).filter(UserRole.id == user_role_uuid).first()
    if not user_role_Delete:
        raise HTTPException(status_code=404, detail="User Role Not Deleted")
    
    db.delete(user_role_Delete)
    db.commit()
    return {"detail": "User Role Deleted"}

def change_password(db: Session, user_passwords: user_schema.ChangePasswordRequest):
    user_data = db.query(User).filter(User.id == user_passwords.user_id).first()
    if not user_data:
        raise HTTPException(status_code=404, detail="User Not Found")
    
    if not pwd_context.verify(user_passwords.current_password, user_data.password):
        raise HTTPException(
            status_code=401,
            detail="Incorrect current password"
        )
    
    hashed_password = pwd_context.hash(user_passwords.new_password)

    user_data.password = hashed_password
    db.commit()
    db.refresh(user_data)
    
    return {"message": "Password updated successfully"}

def user_activity_log(db: Session, activity_log: activity_log_scheme.ActivityLogBase):
    db_user_activity = ActivityLog(user_id=activity_log.user_id, ip_address=activity_log.ip_address, login_time=datetime.utcnow())
    db.add(db_user_activity)
    db.commit()
    db.refresh(db_user_activity)

    return db_user_activity

def all_activity_log(db: Session):
    all_activity = (
        db.query(User)
        .join(ActivityLog, User.id == ActivityLog.user_id)
        .all()
    )
    return all_activity

def user_activity_log_details(db: Session, activity_log_detail: activity_log_details_scheme.ActivityLogDetailsBase):
    db_user_activity_detail = ActivityLogDetails(activity_log_id=activity_log_detail.activity_log_id, action=activity_log_detail.action,detail=activity_log_detail.detail, performed_at=datetime.utcnow())
    db.add(db_user_activity_detail)
    db.commit()
    db.refresh(db_user_activity_detail)

    return db_user_activity_detail

def all_activity_log_details(db: Session):
    results = (
        db.query(
            ActivityLogDetails,
            ActivityLog.ip_address,
            ActivityLog.login_time,
            User.first_name,
            User.last_name,
            User.email
        )
        .join(ActivityLog, ActivityLog.id == ActivityLogDetails.activity_log_id)
        .join(User, User.id == ActivityLog.user_id)
        .all()
    )

    return [
        {
            "activity_log_detail": {
                "id": detail.id,
                "action": detail.action,
                "detail": detail.detail,
                "performed_at": detail.performed_at,
            },
            "user": {
                "first_name": first,
                "last_name": last,
                "email": email
            },
            "activity_log": {
                "ip_address": ip_address,
                "login_time": login_time
            }
        }
        for detail,ip_address, login_time, first, last, email in results
    ]

