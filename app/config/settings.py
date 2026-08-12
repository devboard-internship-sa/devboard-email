from pydantic import EmailStr, Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    INTERNAL_SERVICE_SECRET: SecretStr = Field(..., min_length=32)

    DEVBOARD_AUTH_URL: str = Field(..., min_length=1)
    FRONTEND_URL: str = Field(default="app", min_length=1)

    EMAILS_FROM_EMAIL: EmailStr = Field(default="sgrd.suport@gmail.com")
    EMAILS_FROM_NAME: str = Field(default="DevBoard")

    SMTP_HOST: str = Field(default="smtp.gmail.com")
    SMTP_PORT: int = Field(default=587)

    SMTP_USER: EmailStr
    SMTP_PASSWORD: SecretStr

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
