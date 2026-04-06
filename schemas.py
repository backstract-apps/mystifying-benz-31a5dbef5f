from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class MaysonPlatformAuthOtp(BaseModel):
    email: str
    otp: str
    validity: Optional[str]=None
    created_at: datetime.time


class ReadMaysonPlatformAuthOtp(BaseModel):
    email: str
    otp: str
    validity: Optional[str]=None
    created_at: datetime.time
    class Config:
        from_attributes = True


class Newtable(BaseModel):
    username: Optional[str]=None
    password: Optional[str]=None


class ReadNewtable(BaseModel):
    username: Optional[str]=None
    password: Optional[str]=None
    class Config:
        from_attributes = True


class MaysonPlatformAuth(BaseModel):
    email: str
    password: str
    is_verified: Optional[str]=None
    created_at: datetime.time


class ReadMaysonPlatformAuth(BaseModel):
    email: str
    password: str
    is_verified: Optional[str]=None
    created_at: datetime.time
    class Config:
        from_attributes = True




class PostNewtable(BaseModel):
    username: Optional[str]=None
    password: Optional[str]=None

    class Config:
        from_attributes = True



class PutNewtableId(BaseModel):
    id: Union[int, float] = Field(...)
    username: Optional[str]=None
    password: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuth2faEmailVerify(BaseModel):
    email: str = Field(..., max_length=100)
    otp: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuth2faEmailLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuth2faEmailRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetNewtableIdQueryParams(BaseModel):
    """Query parameter validation for get_newtable_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNewtableIdQueryParams(BaseModel):
    """Query parameter validation for delete_newtable_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAgentQueryParams(BaseModel):
    """Query parameter validation for get_agent"""
    prompt: Optional[str] = Field(None)

    class Config:
        populate_by_name = True
