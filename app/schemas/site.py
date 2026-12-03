from sqlmodel import SQLModel

class SiteCreate(SQLModel):
    name: str
    address: str
    latitude: float
    longitude: float

class SiteRead(SQLModel):
    id: int
    name: str
    address: str
    latitude: float
    longitude: float
    session_id: int
