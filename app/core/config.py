from pydantic import BaseModel, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class AppConfig(BaseModel):
    log_level: str = "INFO"


class AnilistConfig(BaseModel):
    api_url: str = "https://graphql.anilist.co"
    username: str


class DatabaseConfig(BaseModel):
    path: str = "./storage/db/aniscrape.sqlite"
    auto_flush: bool = True


class DiscordConfig(BaseModel):
    webhook_url: str
    notify_on_error: bool = False


class SchedulerConfig(BaseModel):
    interval_hours: int = 1
    timezone: str = "Europe/Ljubljana"

    @field_validator("interval_hours")
    @classmethod
    def validate_interval(cls, v: int) -> int:
        if v < 1:
            print(
                f"WARNING: Scheduler interval ({v} minutes) is too short. "
                f"Minimum interval is 1 hour. Using that instead."
            )
            return 1
        return v


class Config(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_nested_delimiter="_",
        env_nested_max_split=1,
        extra="ignore",
    )

    app: AppConfig = AppConfig()
    anilist: AnilistConfig
    database: DatabaseConfig = DatabaseConfig()
    discord: DiscordConfig
    scheduler: SchedulerConfig = SchedulerConfig()


# Load the configuration
config = Config()
