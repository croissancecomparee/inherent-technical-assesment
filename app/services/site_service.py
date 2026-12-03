from sqlmodel import Session as DBSession

from app.models.site import Site
from app.models.eligibility_session import EligibilitySession
from app.repositories import (
    site_repository as repository,
    eligibility_session_repository as session_repository
)

from app.schemas.paginated_response import PaginatedResponse

def get_all_sites(db: DBSession, code: str) -> PaginatedResponse[Site]:
    eligibility_session = session_repository.get_by_code(db, code)

    if eligibility_session is None:
        return None

    sites = repository.get_all_by_session_code(db, code)
    total = repository.count_by_session_code(db, code)

    return PaginatedResponse(items=sites, itemCount=len(sites), totalItemCount=total)


def create_site(db: DBSession, name: str, address: str, latitude: float, longitude: float):
    eligibility_session = session_repository.get_by_code(db, code)

    if eligibility_session is None:
        return None

    site = Site(
        name=name,
        address=address,
        latitude=latitude,
        longitude=longitude,
        session_id=eligibility_session.id
    )

    return repository.create(db, site)


def delete_site(db: DBSession, site_id: int):
    site = repository.get_by_id(db, site_id)

    if site is None:
        return None

    repository.delete(db, site)

    return site