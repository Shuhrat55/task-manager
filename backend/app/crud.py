import uuid
from sqlalchemy.orm import Session
from sqlalchemy import select
from . import models, schemas

def create_user(db: Session, data: schemas.UserCreate):
    obj = models.User(**data.model_dump())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

def list_users(db: Session):
    return db.scalars(select(models.User)).all()

def create_project(db: Session, data: schemas.ProjectCreate):
    obj = models.Project(**data.model_dump())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

def list_projects(db: Session, owner_id: uuid.UUID | None = None):
    q = select(models.Project).order_by(models.Project.created_at.desc())
    if owner_id:
        q = q.where(models.Project.owner_id == owner_id)
    return db.scalars(q).all()

def create_task(db: Session, data: schemas.TaskCreate):
    exists = db.scalar(
        select(models.Task).where(
            models.Task.project_id == data.project_id,
            models.Task.title == data.title
        )
    )
    if exists:
        return None
    obj = models.Task(**data.model_dump())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

def list_tasks(db: Session, project_id=None, status=None, assignee_id=None, limit=200):
    q = select(models.Task).order_by(models.Task.created_at.desc()).limit(limit)
    if project_id: q = q.where(models.Task.project_id == project_id)
    if status: q = q.where(models.Task.status == status)
    if assignee_id: q = q.where(models.Task.assignee_id == assignee_id)
    return db.scalars(q).all()

def update_task(db: Session, task_id: uuid.UUID, data: schemas.TaskUpdate):
    obj = db.get(models.Task, task_id)
    if not obj: return None
    for k, v in data.model_dump(exclude_unset=True).items():
        setattr(obj, k, v)
    db.commit(); db.refresh(obj)
    return obj

def delete_task(db: Session, task_id: uuid.UUID):
    obj = db.get(models.Task, task_id)
    if not obj: return False
    db.delete(obj); db.commit()
    return True

def add_comment(db: Session, task_id: uuid.UUID, data: schemas.CommentCreate):
    obj = models.Comment(task_id=task_id, **data.model_dump())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

def list_comments(db: Session, task_id: uuid.UUID):
    return db.scalars(select(models.Comment).where(models.Comment.task_id == task_id).order_by(models.Comment.created_at)).all()

def create_label(db: Session, data: schemas.LabelCreate):
    obj = models.Label(**data.model_dump())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

def list_labels(db: Session):
    return db.scalars(select(models.Label)).all()

def add_label_to_task(db: Session, task_id: uuid.UUID, label_id: uuid.UUID):
    task = db.get(models.Task, task_id)
    label = db.get(models.Label, label_id)
    if not task or not label: return False
    if label not in task.labels:
        task.labels.append(label)
        db.commit()
    return True