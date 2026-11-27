# app/database.py
# Database connection setup (SQLAlchemy 2.0 style, SQLite file).

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# SQLite file will be created in the project folder as issues.db
DATABASE_URL = "sqlite:///./issues.db"

# check_same_thread=False: FastAPI runs sync endpoints in a thread pool,
# and SQLite by default refuses to be used from a different thread.
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# Each request gets its own Session created from this factory.
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


class Base(DeclarativeBase):
    """Parent class for all ORM models."""


def get_db():
    """FastAPI dependency: give a DB session to the endpoint, close it after."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
