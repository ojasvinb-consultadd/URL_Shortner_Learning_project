from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.db.models import HealthTable
from app.db.session import get_db
router = APIRouter()


@router.get("/health")
async def health_check(db: AsyncSession = Depends(get_db)):
    smt = select(HealthTable)

    try:
        response = await db.execute(smt)

        row = response.scalars().first()

        return {
            "status" : "active"
        }
    except HTTPException as e:
        raise HTTPException(status_code=503,detail= f"DB inactive :{e}")
    




    