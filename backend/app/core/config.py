from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import URL
#dialect+driver://username:password@host:port/database
class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "Job Tracker"

    # Database
    postgres_user: str
    postgres_password: str
    postgres_db: str
    postgres_host: str = "localhost"
    postgres_port: int = 5432

    @property                                   # ← indent to match "def"
    def database_url(self) -> URL:
        database_url = URL.create(
            drivername="postgresql+asyncpg",    # ← was "postregsql"
            username=self.postgres_user,
            password=self.postgres_password,
            host=self.postgres_host,
            port=self.postgres_port,
            database=self.postgres_db,
        )
        return database_url                     # ← remove "self."

settings = Settings()