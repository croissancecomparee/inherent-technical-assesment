from sqlmodel import SQLModel
from .site import SiteRead

class EligibilitySessionCreate(SQLModel):
    name: str
    code: str
    sites: str

class EligibilitySessionRead(SQLModel):
    id: int
    name: str
    code: str
    sites: list[SiteRead] = []
