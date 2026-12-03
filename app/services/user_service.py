from sqlmodel import Session

from app.models.user import User
from app.schemas.user import UserCreate
from app.repositories import user_repository

def register_user(
    session: Session,
    user_data: UserCreate,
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