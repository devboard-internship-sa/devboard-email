from fastapi import APIRouter, BackgroundTasks

from app.schemas.email import EmailMessageResponse, EmailWithTokenRequest
from app.services.email_service import EmailService

router = APIRouter(prefix="/api/email", tags=["Email"])


@router.post("/password/reset", response_model=EmailMessageResponse)
async def forgot_password(
    payload: EmailWithTokenRequest, background_tasks: BackgroundTasks
):
    """Sends emails for resetting user password."""
    background_tasks.add_task(
        EmailService.send_password_reset_email,
        to_email=payload.email,
        reset_token=payload.reset_token,
    )

    return {"message": "If that email exists, a reset link has been sent."}
