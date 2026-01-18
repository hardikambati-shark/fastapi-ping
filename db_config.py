"""
Database configuration module for RDS PostgreSQL connection.
"""
import os
from typing import Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class DatabaseConfig:
    """Database configuration class for RDS PostgreSQL."""
    
    def __init__(self):
        self.host: str = os.getenv("DB_HOST", "localhost")
        self.port: int = int(os.getenv("DB_PORT", "5432"))
        self.database: str = os.getenv("DB_NAME", "postgres")
        self.user: str = os.getenv("DB_USER", "postgres")
        self.password: str = os.getenv("DB_PASSWORD", "")
        self.min_size: int = int(os.getenv("DB_MIN_SIZE", "5"))
        self.max_size: int = int(os.getenv("DB_MAX_SIZE", "10"))
    
    def get_connection_string(self) -> str:
        """Get PostgreSQL connection string."""
        return f"postgresql://{self.user}:{self.password}@{self.host}:{self.port}/{self.database}"
    
    def get_dsn(self) -> str:
        """Get PostgreSQL DSN string for asyncpg."""
        return f"postgresql://{self.user}:{self.password}@{self.host}:{self.port}/{self.database}"


# Global database configuration instance
db_config = DatabaseConfig()
