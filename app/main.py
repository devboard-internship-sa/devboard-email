from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import email
from app.config.settings import settings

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
