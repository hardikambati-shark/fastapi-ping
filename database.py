"""
Database utility module for managing PostgreSQL connections.
"""
import asyncpg
from typing import Optional
from contextlib import asynccontextmanager
from db_config import db_config


class Database:
    """Database connection pool manager."""
    
    def __init__(self):
        self.pool: Optional[asyncpg.Pool] = Nonew
    
    async def connect(self):
        """Create database connection pool."""
        try:
            self.pool = await asyncpg.create_pool(
                dsn=db_config.get_dsn(),
                min_size=db_config.min_size,
                max_size=db_config.max_size,
                command_timeout=60
            )
            print(f"Connected to database: {db_config.database} at {db_config.host}:{db_config.port}")
        except Exception as e:
            print(f"Error connecting to database: {e}")
            raise
    
    async def disconnect(self):
        """Close database connection pool."""
        if self.pool:
            await self.pool.close()
            print("Database connection pool closed")
    
    async def execute(self, query: str, *args):
        """Execute a query without returning results."""
        async with self.pool.acquire() as connection:
            return await connection.execute(query, *args)
    
    async def fetch(self, query: str, *args):
        """Fetch all rows from a query."""
        async with self.pool.acquire() as connection:
            return await connection.fetch(query, *args)
    
    async def fetchrow(self, query: str, *args):
        """Fetch a single row from a query."""
        async with self.pool.acquire() as connection:
            return await connection.fetchrow(query, *args)
    
    async def fetchval(self, query: str, *args):
        """Fetch a single value from a query."""
        async with self.pool.acquire() as connection:
            return await connection.fetchval(query, *args)
    
    @asynccontextmanager
    async def transaction(self):
        """Context manager for database transactions."""
        async with self.pool.acquire() as connection:
            async with connection.transaction():
                yield connection


# Global database instance
db = Database()
