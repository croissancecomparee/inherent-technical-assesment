from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session

from app.core.database import get_session
from app.schemas.paginated_response import PaginatedResponse
from app.schemas.eligibility_session import (
    EligibilitySessionCreate,
    EligibilitySessionRead
)
from app.services import eligibility_session_service as service

router = APIRouter(prefix="/sessions", tags=["Sessions"])


@router.post(
    "",
    response_model=EligibilitySessionRead,
    status_code=201
)
def create_session(
    data: EligibilitySessionCreate,
    db: Session = Depends(get_session)
):
    return service.create_session(db, data.name)


@router.get("", response_model=PaginatedResponse[EligibilitySessionRead])
def get_sessions(db: Session = Depends(get_session)):
    return service.get_all_sessions(db)


@router.delete("/{code}", status_code=204)
def delete_session(
    code: str,
    db: Session = Depends(get_session)
):
    session = service.delete_session(db, code)

    if session is None:
        raise HTTPException(
            status_code=404,
            detail="Session not found"
        )

    return None