from sqlmodel import Session as DBSession

from app.models.site import Site
from app.repositories import site_repository as repository


def get_all_sites(db: DBSession):
    return repository.get_all(db)


def create_site(db: DBSession, name: str, address: str, latitude: float, longitude: float):
    site = Site(
        name=name,
        address=address,
        latitude= latitude,
        longitude=longitude,
    )

    return repository.create(db, site)


def delete_site(db: DBSession, site_id: int):
    site = repository.get_by_id(db, site_id)

    if site is None:
        return None

    repository.delete(db, site)

    return site