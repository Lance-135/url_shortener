from datetime import datetime, timezone
from fastapi import Depends, Request, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql.functions import current_time
from app.database import get_db
from app.sqlalchemy_models.frequency import Frequency


async def rate_limiter(request: Request, db: AsyncSession = Depends(get_db)):
    """Dependency to limit user requests"""
    user_ip = request.client.host
    frequency_data = await get_frequency_data_for_user(db=db, user_ip=user_ip)

    if not frequency_data:
        await create_frequency_record(db=db, user_ip=user_ip)
        return
    current_time = datetime.now(timezone.utc)
    time_difference = (current_time - frequency_data.window_start_at).total_seconds()

    if time_difference >= 60:
        print("time difference is greater")
        frequency_data.click_counter = 1
        frequency_data.window_start_at = current_time
        db.add(frequency_data)
        await db.commit()
        return
    else:
        limit = 5
        if frequency_data.click_counter >= limit:
            raise HTTPException(
                status_code=429,  # Too Many Requests
                detail={
                    "error": "Too many requests, try again later",
                    "wait_time": int(60 - time_difference),
                },
            )
        frequency_data.click_counter += 1
        db.add(frequency_data)
        await db.commit()
        return


async def get_frequency_data_for_user(db: AsyncSession, user_ip: str):
    """Fetch click count for the user"""
    result = await db.execute(select(Frequency).filter(Frequency.user_ip == user_ip))
    return result.scalar_one_or_none()


async def create_frequency_record(db: AsyncSession, user_ip: str):
    """Create new frequency record for user"""
    record = Frequency(user_ip=user_ip, click_counter=1)
    db.add(record)
    await db.commit()
    return None
