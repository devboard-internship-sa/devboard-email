import socket

from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware

from app.config.logging import logger
from app.config.settings import settings
from app.routers import email

app = FastAPI(title="DevBoard Email")

origins = [settings.DEVBOARD_AUTH_URL]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(email.router)


@app.get("/")
def read_root():
    return {"message": "DevBoard Email Microservice Running"}


@app.get("/health")
async def health_check():
    """Checks if the email microservice and its SMTP connection are healthy."""
    try:
        with socket.create_connection(
            (settings.SMTP_HOST, settings.SMTP_PORT), timeout=3
        ):
            pass
        return {"status": "healthy", "service": "email"}
    except Exception as e:
        logger.warning(f"SMTP server unreachable: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="SMTP server unreachable.",
        )
