from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from app.core.database import get_session
from app.schemas.paginated_response import PaginatedResponse
from app.schemas.site import SiteCreate, SiteRead
from app.services import site_service as service

router = APIRouter(
    prefix="/sessions/{code}/sites",
    tags=["Sites"]
)


@router.get("", response_model=PaginatedResponse[SiteRead])
def get_sites(
    code: str,
    db: Session = Depends(get_session)
):
    sites = service.get_all_sites(db, code)

    if sites is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Eligibility session not found"
        )

    return sites


@router.post(
    "",
    response_model=SiteRead,
    status_code=status.HTTP_201_CREATED
)
def create_site(
    code: str,
    data: SiteCreate,
    db: Session = Depends(get_session)
):
    site = service.create_site(db, code, data)

    if site is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Eligibility session not found"
        )

    return site


@router.delete("/{site_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_site(
    code: str,
    site_id: int,
    db: Session = Depends(get_session)
):
    deleted = service.delete_site(db, code, site_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Site not found"
        )

    return None