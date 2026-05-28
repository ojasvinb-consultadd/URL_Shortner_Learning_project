from fastapi import FastAPI
from sqlalchemy import select



from app.api.api import router
from app.db.models import HealthTable
from app.db.session import SessionLocal

from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI,):

    async with SessionLocal() as db:
        result = await db.execute(
            select(HealthTable)
        )

        existing = result.scalars().first()

        if existing is None:
            row = HealthTable(id = 1,name = "healthy")
            db.add(row)
            await db.commit()
            print("db health table initialized")
        
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(router)
