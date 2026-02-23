import os
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# SQLite path (change to Postgres if needed)

DB_PATH = os.environ.get("CRONSHIELD_DB", "sqlite:///cronshield.db")
engine = create_engine(DB_PATH, future=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()