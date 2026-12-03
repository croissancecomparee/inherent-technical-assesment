from sqlmodel import Session

from app.models.session import EligibilitySession
from app.schemas.session import EligibilitySessionCreate
from app.repositories import user_repository

def register_eligibility_session(
    session: Session,
    user_data: EligibilitySessionCreate,
):
    existing_user = user_repository.get_user_by_email(
        session,
        user_data.email
    )

    if existing_user:
        raise ValueError("Email already registered")

    # to do
    # hachage du mot de passe

    user = User(
        email=user_data.email,
        username=user_data.username,
        hashed_password="hash_to_generate",
    )

    return user_repository.create_user(session, user)