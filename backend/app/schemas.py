import uuid
from datetime import datetime
from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    role: str = "member"

class UserOut(BaseModel):
    id: uuid.UUID
    name: str
    email: EmailStr
    role: str
    class Config:
        from_attributes = True

class ProjectCreate(BaseModel):
    name: str
    description: str | None = None
    owner_id: uuid.UUID | None = None

class ProjectOut(BaseModel):
    id: uuid.UUID
    name: str
    description: str | None
    owner_id: uuid.UUID | None
    class Config:
        from_attributes = True

class TaskCreate(BaseModel):
    title: str
    description: str | None = None
    status: str = "todo"
    priority: str = "normal"
    assignee_id: uuid.UUID | None = None
    due_date: datetime | None = None
    project_id: uuid.UUID

class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    status: str | None = None
    priority: str | None = None
    assignee_id: uuid.UUID | None = None
    due_date: datetime | None = None

class TaskOut(BaseModel):
    id: uuid.UUID
    title: str
    description: str | None
    status: str
    priority: str
    assignee_id: uuid.UUID | None
    due_date: datetime | None
    project_id: uuid.UUID
    class Config:
        from_attributes = True

class CommentCreate(BaseModel):
    text: str
    author_id: uuid.UUID | None = None

class CommentOut(BaseModel):
    id: uuid.UUID
    text: str
    task_id: uuid.UUID
    author_id: uuid.UUID | None
    class Config:
        from_attributes = True

class LabelCreate(BaseModel):
    name: str
    color: str = "#cccccc"

class LabelOut(BaseModel):
    id: uuid.UUID
    name: str
    color: str
    class Config:
        from_attributes = True