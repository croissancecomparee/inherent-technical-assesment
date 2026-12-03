from sqlmodel import Session, select
from app.models.eligibility_session import EligibilitySession

# def get_user_by_email(session: Session, email:str):
#     statement = select(EligibilitySession).where(EligibilitySession.email == email)

#     return session.exec(statement).first()

def create_eligibility_session(session: Session, eligibility_session: EligibilitySession):
    session.add(eligibility_session)
    session.commit()
    session.refresh(eligibility_session)

    return eligibility_session