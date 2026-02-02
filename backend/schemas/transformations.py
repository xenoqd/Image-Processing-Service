from pydantic import BaseModel
from typing import Optional


class Resize(BaseModel):
    width: int
    height: int


class Filters(BaseModel):
    grayscale: Optional[bool] = False
    sepia: Optional[bool] = False


class Transformations(BaseModel):
    resize: Optional[Resize] = None
    rotate: Optional[int] = None
    format: Optional[str] = None
    filters: Optional[Filters] = None
