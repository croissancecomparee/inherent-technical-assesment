from sqlmodel import Session, select
from app.models.site import Site
from app.models.eligibility_session import EligibilitySession

def get_all_by_session_code(db: Session, code: str):
    statement = (
        select(Site)
        .join(EligibilitySession)
        .where(EligibilitySession.code == code)
    )

    return db.exec(statement).all()


def count_by_session_code(db: Session, code: str) -> int:
    statement = (
        select(Site)
        .join(EligibilitySession)
        .where(EligibilitySession.code == code)
    )

    return len(db.exec(statement).all())

def get_by_id(db: Session, site_id: int):
    return db.get(Site, site_id)


def get_by_code(db: Session, code: str):
    statement = select(Site).where(
        Site.code == code
    )
    return db.exec(statement).first()

def create(db: Session, site: Site):
    db.add(site)
    db.commit()
    db.refresh(site)
    return site


def delete(db: Session, site: Site):
    db.delete(site)
    db.commit()