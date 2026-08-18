from fastapi import APIRouter, BackgroundTasks, Depends

from app.config.internal import verify_internal_service_key
from app.schemas.email import (
    EmailAssignMemberRequest,
    EmailMessageResponse,
    EmailWithTokenRequest,
)
from app.services.email_service import EmailService

router = APIRouter(
    prefix="/api/email",
    tags=["Email"],
    dependencies=[Depends(verify_internal_service_key)],
)


@router.post("/password/reset", response_model=EmailMessageResponse)
async def forgot_password(
    payload: EmailWithTokenRequest, background_tasks: BackgroundTasks
):
    """Sends emails for resetting user password."""
    background_tasks.add_task(
        EmailService.send_password_reset_email,
        to_email=payload.email,
        reset_token=payload.token,
    )

    return {"message": "If that email exists, a reset link has been sent."}


@router.post("/validate", response_model=EmailMessageResponse)
async def email_validation(
    payload: EmailWithTokenRequest, background_tasks: BackgroundTasks
):
    """Sends emails for validating user."""
    background_tasks.add_task(
        EmailService.send_email_validation_email,
        to_email=payload.email,
        email_validation_token=payload.token,
    )

    return {"message": "If that email exists, a validation link has been sent."}


@router.post("/member-assign", response_model=EmailMessageResponse)
async def member_assign(
    payload: EmailAssignMemberRequest, background_tasks: BackgroundTasks
):
    """Sends emails for member assignment."""
    background_tasks.add_task(EmailService.send_member_assign_email, data=payload)

    return {"message": "If that email exists, a notification has been sent."}
