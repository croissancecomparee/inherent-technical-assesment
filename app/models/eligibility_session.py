from typing import Optional
from sqlmodel import SQLModel, Field, Relationship

class EligibilitySession(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(min_length=3, max_length=255)
    code: str = Field(
        min_length=5,
        max_length=5,
        unique=True,
        index=True
    )

    sites: list["Site"] = Relationship(
        back_populates="session",
        sa_relationship_kwargs={"cascade": "all, delete-orphan"}
    )