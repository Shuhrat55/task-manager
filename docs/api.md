# API

## Users
- POST /api/v1/users
- GET /api/v1/users

## Projects
- POST /api/v1/projects
- GET /api/v1/projects

## Tasks
- POST /api/v1/tasks
- GET /api/v1/tasks?project_id=&status=&assignee_id=&limit=
- PATCH /api/v1/tasks/{task_id}
- DELETE /api/v1/tasks/{task_id}

## Comments
- POST /api/v1/tasks/{task_id}/comments
- GET /api/v1/tasks/{task_id}/comments

## Labels
- POST /api/v1/labels
- GET /api/v1/labels
- POST /api/v1/tasks/{task_id}/labels/{label_id}

Авторизация: заголовок X-Api-Key для всех /api/v1/*.