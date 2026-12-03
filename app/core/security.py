import secrets
import string

def generate_session_code() -> str:
    characters = string.ascii_uppercase + string.digits

    return ''.join(
        secrets.choice(characters)
        for _ in range(5)
    )