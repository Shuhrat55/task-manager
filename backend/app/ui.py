from fastapi import APIRouter, Request, Depends, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from . import crud, schemas
from .db import get_db
from .settings import settings
from .security import require_api_key

deps = [Depends(require_api_key)] if settings.ui_require_api_key else []
router = APIRouter(prefix="/ui", dependencies=deps)
templates = Jinja2Templates(directory="app/templates")

def ensure_default_project(db: Session):
    projects = crud.list_projects(db)
    if not projects:
        return crud.create_project(db, schemas.ProjectCreate(
            name="Default Project",
            description="Проект по умолчанию"
        ))
    return projects[0]

@router.get("", response_class=HTMLResponse)
def board(request: Request, db: Session = Depends(get_db)):
    ensure_default_project(db)
    tasks = crud.list_tasks(db)
    columns = {"todo": [], "in_progress": [], "review": [], "done": []}
    for t in tasks:
        columns.setdefault(t.status, []).append(t)
    return templates.TemplateResponse("board.html", {
        "request": request, "columns": columns
    })

@router.post("/tasks")
def create_task(
    title: str = Form(...),
    description: str = Form(""),
    priority: str = Form("normal"),
    db: Session = Depends(get_db),
):
    project = ensure_default_project(db)
    crud.create_task(db, schemas.TaskCreate(
        title=title,
        description=description or None,
        priority=priority,
        project_id=project.id,
    ))
    return RedirectResponse("/ui", status_code=303)

@router.post("/tasks/{task_id}/status")
def change_status(task_id: str, status: str = Form(...), db: Session = Depends(get_db)):
    crud.update_task(db, task_id, schemas.TaskUpdate(status=status))
    return RedirectResponse("/ui", status_code=303)