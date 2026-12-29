from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class PromiseBase(BaseModel):
    text: str
    citation: str

class PromiseCreate(PromiseBase):
    pass

class Promise(PromiseBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

class LoginRequest(BaseModel):
    username: str
    password: str

