from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str
    redis_url: str = "redis://redis:6379/0"

    jwt_secret: str
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60

    webhook_signing_secret: str
    webhook_replay_window_seconds: int = 300

    ai_mode: str = "mock"
    ollama_base_url: str = "http://host.docker.internal:11434"
    ai_model: str = "qwen3.5:4b"

    max_workflow_retries: int = 5
    stuck_after_seconds: int = 300
    four_eyes_required: bool = True

    bootstrap_tenant: str = "demo-bank"
    bootstrap_submitter_username: str = "submitter"
    bootstrap_submitter_password: str
    bootstrap_approver_username: str = "approver"
    bootstrap_approver_password: str
    bootstrap_operator_username: str = "operator"
    bootstrap_operator_password: str

    model_config = SettingsConfigDict(
        env_file=".env", extra="ignore", hide_input_in_errors=True
    )

    @field_validator("jwt_secret", "webhook_signing_secret", "bootstrap_submitter_password",
                     "bootstrap_approver_password", "bootstrap_operator_password")
    @classmethod
    def reject_weak_credentials(cls, value: str) -> str:
        if len(value) < 32 or value.lower().startswith(("change", "replace", "placeholder")):
            raise ValueError("Configure a unique random credential of at least 32 characters")
        return value

    @field_validator("database_url")
    @classmethod
    def reject_demo_database(cls, value: str) -> str:
        from urllib.parse import urlsplit

        password = urlsplit(value).password
        if not password or len(password) < 32 or password.lower().startswith(("change", "replace")):
            raise ValueError("Configure a database password of at least 32 characters")
        return value


settings = Settings()
