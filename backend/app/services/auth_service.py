from sqlalchemy.orm import Session
from backend.app.models.user_model import User
from backend.app.schemas.user_schema import UserCreate
from backend.app.core.security import hash_password


def create_user(db: Session, user: UserCreate):
    """
    Create a new user in the database.
    """

    # Check whether email already exists
    existing_user = (
        db.query(User)
        .filter(User.email == user.email)
        .first()
    )

    if existing_user:
        return None

    # Create new database object
    db_user = User(
        full_name=user.full_name,
        email=user.email,
        hashed_password=hash_password(user.password)
    )

    db.add(db_user)

    db.commit()

    db.refresh(db_user)

    return db_user