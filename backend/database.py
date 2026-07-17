from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from config import DATABASE_URL

# ----------------------------------
# Database Engine
# ----------------------------------

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}  # Required for SQLite
)

# ----------------------------------
# Session Factory
# ----------------------------------

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# ----------------------------------
# Base Class for all Models
# ----------------------------------

Base = declarative_base()

# ----------------------------------
# Dependency for FastAPI
# ----------------------------------

def get_db():
    """
    Creates a new database session
    for every request and closes it
    automatically afterwards.
    """
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()