from pydantic import BaseModel
from uuid import UUID
from datetime import datetime


class ImageOut(BaseModel):
    id: UUID
    url: str
    width: int
    height: int
    format: str
    size_bytes: int
    created_at: datetime
