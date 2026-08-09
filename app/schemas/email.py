from pydantic import BaseModel, EmailStr


class EmailWithTokenRequest(BaseModel):
    token: str
    email: EmailStr

class EmailMessageResponse(BaseModel):
    message: str