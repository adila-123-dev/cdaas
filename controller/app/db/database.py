
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# Base class for all database models
class Base(DeclarativeBase):
    pass


# Locate the controller/.env file
ENV_FILE = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(ENV_FILE)

# Read database URL
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL is not configured")

# Create SQLAlchemy Engine
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

# Create Session factory
SessionLocal = sessionmaker(
    bind=engine, #Which Engine should the Session use?
    autoflush=False, #	Don't automatically flush before queries
    autocommit=False #Don't automatically commit transactions
)

# Provide a database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
