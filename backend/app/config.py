from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Read from the environment or a gitignored .env; see .env.example.
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = "postgresql+psycopg://attendance:change-me@127.0.0.1:5432/attendance"
    debug: bool = False


settings = Settings()
