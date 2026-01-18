from fastapi import FastAPI, HTTPException
from contextlib import asynccontextmanager
from typing import List, Dict, Any
from database import db


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for startup and shutdown events."""
    # Startup: Connect to database
    await db.connect()
    yield
    # Shutdown: Disconnect from database
    await db.disconnect()


app = FastAPI(lifespan=lifespan)


@app.get("/")
def ping():
    return {"message": "giggity giggity good"}


@app.get("/stocks", response_model=List[Dict[str, Any]])
async def get_all_stocks():
    try:
        rows = await db.fetch("SELECT * FROM stocks")
        stocks = [dict(row) for row in rows]
        return stocks
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"{str(e)}"
        )
