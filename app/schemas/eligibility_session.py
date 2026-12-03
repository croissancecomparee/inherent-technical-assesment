from typing import List
from sqlmodel import SQLModel, Field
from .site import SiteRead


class EligibilitySessionCreate(SQLModel):
    name: str = Field(min_length=3, max_length=255)


class EligibilitySessionRead(SQLModel):
    id: int
    name: str
    code: str
    sites: List[SiteRead] = []