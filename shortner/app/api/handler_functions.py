import secrets
from datetime import datetime, timezone, timedelta
import string
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from app.settings import settings
from app.api.db_service import DBService


def generate_url_alias():
    characters = string.ascii_letters + string.digits
    return "".join(secrets.choice(characters) for _ in range(settings.ALIAS_LENGTH))


async def create_alias(db: AsyncSession, real_url: str, user_ip: str):
    # Check if the user has already made a shortcut url for the url
    row = await DBService.get_alias_by_ip_and_actual_url(
        db=db, real_url=real_url, user_ip=user_ip
    )
    # if yes return that shortcut
    if row:
        return row[0]
    # if not generate new _alias, save in database
    alias = generate_url_alias()

    # Create a record in database
    await DBService.create_alias_record(
        db=db, alias=alias, real_url=real_url, user_ip=user_ip
    )
    await db.commit()
    return alias


async def get_real_url(db: AsyncSession, alias: str):
    """Handler function to fetch real url"""
    row = await DBService.get_real_url_by_alias(db=db, alias=alias)
    if row:
        await DBService.create_click_record(db=db, short_url_id=row.id)
        await db.commit()
        return row.actual_url
    else:
        raise LookupError("Invalid url")


async def get_all_urls(db: AsyncSession):
    """handler function to retrive all shortened url data"""
    data = await DBService.get_all_shortened_urls(db=db)
    return data


async def get_click_data_for_alias(db: AsyncSession, alias_id: UUID):
    """Handler function to fetch click data for a alias url"""
    since = datetime.now(timezone.utc) - timedelta(days=7)
    data = await DBService.get_click_info_for_alias(
        db=db, alias_id=alias_id, time=since
    )
    clicks_by_day = {str(row.day): row.clicks for row in data}
    result = []
    for i in range(1, 8):
        day = str((since + timedelta(days=i)).date())
        result.append({"day": day, "clicks": clicks_by_day.get(day, 0)})
    return result
