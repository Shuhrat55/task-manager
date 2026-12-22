import uuid
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from . import crud, schemas
from .db import get_db
from .security import require_api_key

router = APIRouter(prefix="/api/v1", dependencies=[Depends(require_api_key)])

@router.post("/users", response_model=schemas.UserOut)
def create_user(data: schemas.UserCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_user(db, data)
    except Exception:
        raise HTTPException(status_code=409, detail="Email already exists")

@router.get("/users", response_model=list[schemas.UserOut])
def list_users(db: Session = Depends(get_db)):
    return crud.list_users(db)

@router.post("/projects", response_model=schemas.ProjectOut)
def create_project(data: schemas.ProjectCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_project(db, data)
    except Exception:
        raise HTTPException(status_code=409, detail="Project already exists")

@router.get("/projects", response_model=list[schemas.ProjectOut])
def list_projects(owner_id: uuid.UUID | None = None, db: Session = Depends(get_db)):
    return crud.list_projects(db, owner_id)

@router.post("/tasks", response_model=schemas.TaskOut)
def create_task(data: schemas.TaskCreate, db: Session = Depends(get_db)):
    obj = crud.create_task(db, data)
    if not obj:
        raise HTTPException(status_code=409, detail="Task title already exists in project")
    return obj

@router.get("/tasks", response_model=list[schemas.TaskOut])
def list_tasks(project_id: uuid.UUID | None = None, status: str | None = None,
               assignee_id: uuid.UUID | None = None, limit: int = 200, db: Session = Depends(get_db)):
    return crud.list_tasks(db, project_id, status, assignee_id, limit)

@router.patch("/tasks/{task_id}", response_model=schemas.TaskOut)
def update_task(task_id: uuid.UUID, data: schemas.TaskUpdate, db: Session = Depends(get_db)):
    obj = crud.update_task(db, task_id, data)
    if not obj: raise HTTPException(status_code=404, detail="Task not found")
    return obj

@router.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: uuid.UUID, db: Session = Depends(get_db)):
    if not crud.delete_task(db, task_id):
        raise HTTPException(status_code=404, detail="Task not found")

@router.post("/tasks/{task_id}/comments", response_model=schemas.CommentOut)
def add_comment(task_id: uuid.UUID, data: schemas.CommentCreate, db: Session = Depends(get_db)):
    return crud.add_comment(db, task_id, data)

@router.get("/tasks/{task_id}/comments", response_model=list[schemas.CommentOut])
def list_comments(task_id: uuid.UUID, db: Session = Depends(get_db)):
    return crud.list_comments(db, task_id)

@router.post("/labels", response_model=schemas.LabelOut)
def create_label(data: schemas.LabelCreate, db: Session = Depends(get_db)):
    return crud.create_label(db, data)

@router.get("/labels", response_model=list[schemas.LabelOut])
def list_labels(db: Session = Depends(get_db)):
    return crud.list_labels(db)

@router.post("/tasks/{task_id}/labels/{label_id}", status_code=204)
def add_label(task_id: uuid.UUID, label_id: uuid.UUID, db: Session = Depends(get_db)):
    if not crud.add_label_to_task(db, task_id, label_id):
        raise HTTPException(status_code=404, detail="Task or label not found")