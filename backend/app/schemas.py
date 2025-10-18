from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserOut(BaseModel):
    id: str = Field(alias="_id")
    name: str
    email: EmailStr
    created_at: datetime

    class Config:
        populate_by_name = True


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class FileMetadata(BaseModel):
    id: str = Field(alias="_id")
    user_id: str
    filename: str
    file_type: str
    upload_date: datetime
    content_extracted: Optional[str] = None
    summary: Optional[str] = None
    keywords: Optional[List[str]] = None
    sentiment: Optional[str] = None
    transcription: Optional[str] = None
    image_caption: Optional[str] = None
    gemini_response: Optional[str] = None

    class Config:
        populate_by_name = True


class QueryIn(BaseModel):
    user_id: str
    query_text: str


class QueryOut(BaseModel):
    id: str = Field(alias="_id")
    user_id: str
    query_text: str
    response_text: str
    timestamp: datetime

    class Config:
        populate_by_name = True


