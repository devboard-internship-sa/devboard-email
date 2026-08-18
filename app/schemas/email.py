from enum import StrEnum

from pydantic import BaseModel, EmailStr


class ResourceType(StrEnum):
    PROJECT = "project"
    TEAM = "team"


class UserShortInfo(BaseModel):
    last_name: str
    first_name: str


class EmailWithTokenRequest(BaseModel):
    token: str
    email: EmailStr


class EmailMessageResponse(BaseModel):
    message: str


class EmailAssignMemberRequest(BaseModel):
    resource_name: str
    member: UserShortInfo
    email: EmailStr
    resource_type: ResourceType = ResourceType.TEAM
