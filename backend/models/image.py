from sqlmodel import SQLModel, Field
from uuid import UUID, uuid4
from datetime import datetime
from typing import Optional


class Image(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)

    user_id: UUID = Field(foreign_key="user.id")
    parent_id: Optional[UUID] = None

    original_filename: str
    storage_path: str
    format: str

    width: int
    height: int
    size_bytes: int

    created_at: datetime = Field(default_factory=datetime.utcnow)
