import os
import logging
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("finance_tracker.database")

DATABASE_URL = os.getenv("DATABASE_URL", "mysql+pymysql://root:password@localhost:3306/finance_tracker")
SQLITE_URL = os.getenv("SQLITE_URL", "sqlite:///./finance_tracker.db")

Base = declarative_base()

def get_engine():
    """
    Attempts to connect to MySQL database. If MySQL is unreachable or throws an error,
    it falls back to SQLite so the application remains 100% functional.
    """
    try:
        engine = create_engine(
            DATABASE_URL, 
            pool_pre_ping=True, 
            pool_recycle=3600,
            connect_args={"connect_timeout": 3}
        )
        # Test connection
        with engine.connect() as conn:
            logger.info("Successfully connected to MySQL database!")
        return engine
    except Exception as e:
        logger.warning(f"Could not connect to MySQL server ({e}). Falling back to local SQLite database.")
        engine = create_engine(SQLITE_URL, connect_args={"check_same_thread": False})
        return engine

engine = get_engine()
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
