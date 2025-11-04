# src/app/core/settings.py
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_prefix="", extra="ignore")

    APP_NAME: str = "SaaS Template"
    APP_ENV: str = "dev"
    APP_DEBUG: bool = True
    ALLOWED_ORIGINS: str = "http://localhost,http://127.0.0.1"
    DATABASE_URL: str = "sqlite:///./data/app.db"


    @property
    def allowed_origins_list(self) -> List[str]:
        return [o.strip() for o in self.ALLOWED_ORIGINS.split(",") if o.strip()]

settings = Settings()
