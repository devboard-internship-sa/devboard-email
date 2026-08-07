from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    DEVBOARD_AUTH_URL: str = Field(..., min_length=1)
    SENDER_EMAIL: str = Field(default="stoicamaria180@gmail.com")
    APP_PASSWORD: str = Field(..., min_length=16)
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


try:
    settings = Settings()
except Exception as e:
    print(e)
    raise SystemExit(1)
