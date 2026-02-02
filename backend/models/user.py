from sqlmodel import SQLModel, Field
from uuid import UUID, uuid4
from typing import Optional


class User(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    username: str = Field(index=True, unique=True)
    hashed_password: str
