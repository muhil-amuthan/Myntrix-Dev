from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Myntrix Dev"
    app_env: str = "development"
    api_key: str = "change-this-to-a-long-random-secret"
    github_token: str
    openai_api_key: str
    openai_base_url: str | None = None
    openai_model: str = "gpt-4.1-mini"
    allowed_repositories: str = ""
    max_files: int = 40
    max_file_bytes: int = 50000
    max_diff_bytes: int = 30000
    run_timeout_seconds: int = 120
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    def repository_allowed(self, full_name: str) -> bool:
        allowed = {item.strip().lower() for item in self.allowed_repositories.split(",") if item.strip()}
        return not allowed or full_name.lower() in allowed


@lru_cache
def get_settings() -> Settings:
    return Settings()
