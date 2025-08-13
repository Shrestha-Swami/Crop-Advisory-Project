import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from core.db.base import Base  # assuming you have base.py exporting Base

DB_TYPE = os.getenv("DATABASE_TYPE", "sqlite").lower()
DB_NAME = os.getenv("DATABASE_NAME", "data/crop_advisory.db")
DATABASE_URL = ""

if DB_TYPE == "sqlite":
    DATABASE_URL = f"sqlite:///{DB_NAME}"
elif DB_TYPE in ("postgresql", "mysql"):
    DATABASE_URL = os.getenv("DATABASE_URL")
else:
    raise ValueError(f"Unsupported DB_TYPE: {DB_TYPE}")

# Create synchronous engine
engine = create_engine(DATABASE_URL, echo=False, future=True)

# Create session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
    future=True
)

# Optional: Dependency for web frameworks to get session and close it properly
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
def get_engine():
    return engine
