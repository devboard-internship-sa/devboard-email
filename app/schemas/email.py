from pydantic import BaseModel, EmailStr


class EmailWithTokenRequest(BaseModel):
    reset_token: str
    email: EmailStr

class EmailMessageResponse(BaseModel):
    message: str