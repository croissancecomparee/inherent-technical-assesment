from sqlmodel import Session, select
from app.models.eligibility_session import EligibilitySession


def get_all(db: Session):
    statement = select(EligibilitySession)
    return db.exec(statement).all()

def count_all(db: Session) -> int:
    statement = select(EligibilitySession)
    return len(db.exec(statement).all())

def get_by_id(db: Session, session_id: int):
    return db.get(EligibilitySession, session_id)


def get_by_code(db: Session, code: str):
    statement = select(EligibilitySession).where(
        EligibilitySession.code == code
    )
    return db.exec(statement).first()


def create(db: Session, session: EligibilitySession):
    db.add(session)
    db.commit()
    db.refresh(session)
    return session


def delete(db: Session, session: EligibilitySession):
    db.delete(session)
    db.commit()