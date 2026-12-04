from collections.abc import Generator

from sqlalchemy.orm import Session

from app.database.session import SessionLocal
from app.database.write_session import WriteSessionLocal


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_write_db() -> Generator[Session, None, None]:
    db = WriteSessionLocal()
    try:
        yield db
    finally:
        db.close()