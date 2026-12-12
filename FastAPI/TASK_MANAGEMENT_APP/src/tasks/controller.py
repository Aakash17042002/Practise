from src.tasks.dtos import TaskSchema
from sqlalchemy.orm import session
from src.tasks.models import TaskModel
from fastapi import HTTPException
from src.users.models import UserModel

def create_task(body:TaskSchema,db:session,user:UserModel):
    data=body.model_dump()
    new_task=TaskModel(title=data["title"],
                       description=data["description"],
                       is_completed=data["is_completed"],
                       user_id=user.id
                       )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task

def get_task(db:session,user:UserModel):
    tasks=db.query(TaskModel).filter(TaskModel.user_id==user.id).all()
    return tasks


def get_one_task(task_id:int,db:session):
    one_task=db.query(TaskModel).get(task_id)
    if not one_task:
        raise HTTPException(status_code=404,detail="task id is wrong")
    else:
        return one_task


def update_task(body:TaskSchema,task_id:int,db:session,user:UserModel):
    one_task=db.query(TaskModel).get(task_id)
    if not one_task:
        raise HTTPException(status_code=404,detail="task id is wrong")

    #one_task.title=body.title
    #one_task.description=body.description
    #one_task.is_completed=body.is_completed
    if one_task.user_id!=user.id:
        raise HTTPException(status_code=401,detail="you are not allowed to update this")

    body=body.model_dump()
    for key,value in body.items():
        setattr(one_task,key,value)

    db.add(one_task)
    db.commit()
    db.refresh(one_task)

    return one_task

def delete_task(task_id:int,db:session,user:UserModel):
    one_task=db.query(TaskModel).get(task_id)
    if not one_task:
        raise HTTPException(status_code=404,detail="task id is wrong")
    if one_task.user_id!=user.id:
        raise HTTPException(status_code=401,detail="you are not allowed to delete this")
    db.delete(one_task)
    db.commit()

    return None