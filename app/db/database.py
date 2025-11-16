# app/db/database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.core.config import settings

# 1. Setup Engine
engine = create_engine(settings.DATABASE_URL)

# 2. Setup Session
# SessionLocal is the class used to create a new session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 3. Setup Base
# Base is the class that our DB models will inherit from
Base = declarative_base()

# 4. Dependency to get a DB session (used by FastAPI endpoints)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()