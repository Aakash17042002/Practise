from fastapi import APIRouter,Depends,status,Request,BackgroundTasks
from src.utils.db import get_db
from src.users.dtos import UserSchema,LoginSchema,UserResponseSchema
from sqlalchemy.orm import Session
from src.users import controller
user_routes=APIRouter(prefix="/user")

@user_routes.post("/register",response_model=UserResponseSchema,status_code=status.HTTP_201_CREATED)
async def register(body:UserSchema,bg_task:BackgroundTasks,db:Session=Depends(get_db)):
    return await controller.register(body,db,bg_task)

@user_routes.post("/Login",status_code=status.HTTP_200_OK)
def login(body:LoginSchema,db:Session=Depends(get_db)):
    return controller.login_user(body,db)

@user_routes.get("/is_auth",status_code=status.HTTP_200_OK,response_model=UserResponseSchema)
def is_auth(request:Request,db=Depends(get_db)):
    return controller.is_authenticated(request,db)