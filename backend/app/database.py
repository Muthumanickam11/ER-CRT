"""
Database configuration and connection management.
Placeholder for future PostgreSQL integration.
"""

import logging
from typing import Optional
from sqlalchemy import create_engine, MetaData
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import StaticPool

from app.config import settings

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Database configuration
DATABASE_URL = settings.DATABASE_URL

# Create SQLAlchemy engine
# For Phase 1, we'll use SQLite in memory as a placeholder
# In future phases, this will be replaced with PostgreSQL
engine = create_engine(
    "sqlite:///./error_logs.db",  # Placeholder database
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
    echo=settings.DEBUG
)

# Create SessionLocal class
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create Base class for models
Base = declarative_base()

# Metadata for database operations
metadata = MetaData()


def get_db() -> Session:
    """
    Dependency to get database session.
    
    Yields:
        Database session
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def create_tables():
    """
    Create all database tables.
    This will be used in future phases when we add database models.
    """
    try:
        Base.metadata.create_all(bind=engine)
        logger.info("Database tables created successfully")
    except Exception as e:
        logger.error(f"Error creating database tables: {str(e)}")
        raise


def drop_tables():
    """
    Drop all database tables.
    Use with caution - this will delete all data.
    """
    try:
        Base.metadata.drop_all(bind=engine)
        logger.info("Database tables dropped successfully")
    except Exception as e:
        logger.error(f"Error dropping database tables: {str(e)}")
        raise


# Future database models will be defined here
# Example structure for Phase 2:

"""
class LogAnalysis(Base):
    __tablename__ = "log_analyses"
    
    id = Column(Integer, primary_key=True, index=True)
    raw_log = Column(Text, nullable=False)
    explanation = Column(Text, nullable=False)
    fix = Column(Text, nullable=False)
    category = Column(String(50), nullable=False)
    confidence = Column(Float, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
"""


# Database health check
def check_database_connection() -> bool:
    """
    Check if database connection is working.
    
    Returns:
        True if connection is successful, False otherwise
    """
    try:
        with engine.connect() as connection:
            connection.execute("SELECT 1")
        logger.info("Database connection successful")
        return True
    except Exception as e:
        logger.error(f"Database connection failed: {str(e)}")
        return False


# Initialize database on import (for future use)
if __name__ == "__main__":
    # This will be used in future phases
    logger.info("Database module loaded successfully")
    logger.info(f"Database URL: {DATABASE_URL}")
    
    # Test connection
    if check_database_connection():
        logger.info("Database is ready for use")
    else:
        logger.warning("Database connection failed - check configuration")
