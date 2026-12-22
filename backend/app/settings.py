from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    project_name: str = "Task Manager"
    api_root_path: str = "/api/v1"
    api_keys: str = "devkey1"
    ui_enabled: bool = True
    ui_require_api_key: bool = False
    database_url: str = "postgresql+psycopg2://postgres:postgres@db:5432/taskmanager"

    @property
    def api_key_set(self) -> set[str]:
        return {k.strip() for k in self.api_keys.split(",") if k.strip()}

settings = Settings()