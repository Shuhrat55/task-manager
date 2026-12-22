from fastapi import FastAPI
from .settings import settings
from .api import router as api_router
from .ui import router as ui_router

app = FastAPI(title=settings.project_name)
app.include_router(api_router)
if settings.ui_enabled:
    app.include_router(ui_router)

@app.get("/health")
def health():
    return {"status": "ok"}