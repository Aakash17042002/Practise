from typing import List

from fastapi import APIRouter,Depends,status
from src.tasks import controller
from src.tasks.dtos import TaskResponseSchema, TaskSchema,TaskOutSchema
from src.utils.db import get_db
from src.utils.helpers import is_authenticated
from src.users.models import UserModel
from sqlalchemy.orm import session
task_routes=APIRouter(prefix="/tasks")

@task_routes.post("/create",response_model=TaskResponseSchema,status_code=status.HTTP_201_CREATED)
def create_task(body:TaskSchema,db:session=Depends(get_db),user:UserModel=Depends(is_authenticated)):
    return controller.create_task(body,db,user)

@task_routes.get("/all_tasks",response_model=List[TaskResponseSchema],status_code=status.HTTP_200_OK)
def get_all_tasks(db:session=Depends(get_db),user:UserModel=Depends(is_authenticated)):
    return controller.get_task(db,user)

@task_routes.get("/one_task/{task_id}",response_model=TaskResponseSchema,status_code=status.HTTP_200_OK)
def get_one_task(task_id:int,db:session=Depends(get_db),user:UserModel=Depends(is_authenticated)):
    return controller.get_one_task(task_id,db)

@task_routes.put("/update_task/{task_id}",response_model=TaskResponseSchema,status_code=status.HTTP_201_CREATED)
def update_one_task(body:TaskSchema,task_id:int,db:session=Depends(get_db),user:UserModel=Depends(is_authenticated)):
    return controller.update_task(body,task_id,db,user)

@task_routes.delete("/delete_task/{task_id}",response_model=None,status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id:int,db:session=Depends(get_db),user:UserModel=Depends(is_authenticated)):
    return controller.delete_task(task_id,db,user)
