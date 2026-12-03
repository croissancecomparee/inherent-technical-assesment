from sqlmodel import Session as DBSession

from app.models.eligibility_session import EligibilitySession
from app.repositories import eligibility_session_repository as repository
from app.core.security import generate_session_code
from app.schemas.paginated_response import PaginatedResponse


def get_all_sessions(db: DBSession):
    sessions = repository.get_all(db)
    total = repository.count_all(db)

    return PaginatedResponse(items=sessions, itemCount=len(sessions), totalItemCount=total)


def create_session(db: DBSession, name: str):
    session = EligibilitySession(
        name=name,
        code=generate_session_code()
    )

    return repository.create(db, session)


def delete_session(db: DBSession, session_id: int):
    session = repository.get_by_id(db, session_id)

    if session is None:
        return None

    repository.delete(db, session)

    return session