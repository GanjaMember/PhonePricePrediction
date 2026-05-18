from pydantic_settings import BaseSettings, SettingsConfigDict


class DatabaseSettings(BaseSettings):
    database_user: str = "appuser"
    database_password: str = "superpassword"
    database_host: str = "localhost"
    database_port: str = "5432"
    database_name: str = "phones"
    echo: bool = False
    pool_size: int = 5

    model_config = SettingsConfigDict(
        env_prefix="DB_",
        env_file_encoding="utf-8",
    )

    @property
    def url(self) -> str:
        return (
            f"postgresql+asyncpg://{self.database_user}:{self.database_password}"
            f"@{self.database_host}:{self.database_port}/{self.database_name}"
        )


def get_db_settings() -> DatabaseSettings:
    return DatabaseSettings()
