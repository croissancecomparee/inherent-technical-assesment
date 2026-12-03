from typing import Optional
from sqlmodel import SQLModel, Field, Relationship

class Site(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

    name: str = Field(min_length=3, max_length=255)
    address: str

    latitude: float
    longitude: float

    session_id: int = Field(
        foreign_key="eligibilitysession.id"
    )

    session: Optional["EligibilitySession"] = Relationship(
        back_populates="sites"
    )