import ssl
from email.message import EmailMessage
from pathlib import Path

import certifi
from aiosmtplib import send
from jinja2 import Environment, FileSystemLoader

from app.config.settings import settings
from app.schemas.email import EmailAssignMemberRequest

TEMPLATES_DIR = Path(__file__).resolve().parent.parent / "templates" / "emails"
jinja_env = Environment(loader=FileSystemLoader(TEMPLATES_DIR))


class EmailService:
    @staticmethod
    async def _send_email(to_email: str, subject: str, html_content: str) -> None:
        message = EmailMessage()
        message["From"] = f"{settings.EMAILS_FROM_NAME} <{settings.EMAILS_FROM_EMAIL}>"
        message["To"] = to_email
        message["Subject"] = subject

        message.set_content(
            "Please view this message in an HTML-compatible email client."
        )
        message.add_alternative(html_content, subtype="html")

        tls_context = ssl.create_default_context(cafile=certifi.where())

        await send(
            message,
            hostname=settings.SMTP_HOST,
            port=settings.SMTP_PORT,
            username=settings.SMTP_USER,
            password=settings.SMTP_PASSWORD.get_secret_value(),
            start_tls=True,
            tls_context=tls_context,
        )

    @classmethod
    async def send_password_reset_email(cls, to_email: str, reset_token: str) -> None:
        template = jinja_env.get_template("password_reset.html")
        reset_url = f"{settings.FRONTEND_URL}/reset-password?token={reset_token}"

        html_content = template.render(
            user_email=to_email,
            reset_url=reset_url,
        )

        await cls._send_email(
            to_email=to_email,
            subject="Password reset request",
            html_content=html_content,
        )

    @classmethod
    async def send_email_validation_email(
        cls, to_email: str, email_validation_token: str
    ) -> None:
        template = jinja_env.get_template("email_validation.html")
        validation_url = (
            f"{settings.FRONTEND_URL}/email-validate?token={email_validation_token}"
        )

        html_content = template.render(
            user_email=to_email,
            validation_url=validation_url,
        )

        await cls._send_email(
            to_email=to_email,
            subject="Email validation request",
            html_content=html_content,
        )

    @classmethod
    async def send_member_assign_email(cls, data: EmailAssignMemberRequest) -> None:
        template = jinja_env.get_template("member_added.html")

        html_content = template.render(
            first_name=data.member.first_name.capitalize(),
            last_name=data.member.last_name.capitalize(),
            resource_name=data.resource_name.capitalize(),
            resource_type=data.resource_type,
        )

        await cls._send_email(
            to_email=data.email,
            subject=f"You've been added to {data.resource_type} {data.resource_name.capitalize()}",
            html_content=html_content,
        )
