from sqlmodel import SQLModel, Field
from pydantic import EmailStr
from typing import Optional

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    phone: int = Field(...,gt=999999999,lt=10000000000)
    email: EmailStr = Field(..., unique=True, index=True)
    hashed_password: str = Field(..., min_length=8)
    #file_path: str

class CreateUser(SQLModel):
    name: str = Field(...,min_length=3,max_length=24)
    phone: int = Field(...,gt=999999999,lt=10000000000)
    email: EmailStr = Field(..., unique=True, index=True)
    password: str = Field(..., min_length=8)

class loginUser(SQLModel):
    email: EmailStr = Field(..., unique=True, index=True)
    password: str = Field(..., min_length=8)

