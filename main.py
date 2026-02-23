from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from routes.user_route import router as user_route
from routes.role_route import router as role_route
from config.db import Base,engine

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust as needed
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(user_route, prefix="/users", tags=["users"])
app.include_router(role_route, prefix="/roles", tags=["roles"])

Base.metadata.create_all(bind=engine)

@app.get('/')
def root():
    return {"message":"Welcome to auth-api"}


