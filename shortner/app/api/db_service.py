from datetime import datetime, timedelta, timezone
from uuid import UUID
from sqlalchemy import select, func, cast, Date
from sqlalchemy.ext.asyncio import AsyncSession
from app.sqlalchemy_models.clicks import Clicks
from app.sqlalchemy_models.urls import Urls


class DBService:

    @staticmethod
    async def create_alias_record(
        db: AsyncSession, alias: str, real_url: str, user_ip: str
    ):
        """Creating new alias record in database"""
        result = db.add(Urls(user_ip=user_ip, actual_url=real_url, alias_url=alias))

    @staticmethod
    async def get_alias_by_ip_and_actual_url(
        db: AsyncSession, real_url: str, user_ip: str
    ):
        """Fetch alias by using real_url and user's ip address"""
        print("here")
        result = await db.execute(
            select(Urls.alias_url).filter(
                Urls.actual_url == real_url, Urls.user_ip == user_ip
            )
        )
        return result.one_or_none()

    @staticmethod
    async def get_real_url_by_alias(db: AsyncSession, alias: str):
        """Fetch the real url using the alias"""
        result = await db.execute(select(Urls).filter(Urls.alias_url == alias))
        return result.scalar_one_or_none()

    @staticmethod
    async def get_all_shortened_urls(db: AsyncSession):
        """Get all shortened_url information"""
        result = await db.execute(select(Urls))
        return result.scalars().all()

    @staticmethod
    async def create_click_record(db: AsyncSession, short_url_id: UUID):
        """Create a new click record for the url"""
        print("creating click record")
        record = Clicks(short_url_id=short_url_id)
        db.add(record)

    @staticmethod
    async def get_click_info_for_alias(
        db: AsyncSession, alias_id: UUID, time: datetime
    ):
        """fetch click information for a url for last 7 days"""
        seven_day_time = datetime.now(timezone.utc) - timedelta(days=7)

        result = await db.execute(
            select(
                cast(Clicks.clicked_at, Date).label("day"),
                func.count(Clicks.id).label("clicks"),
            )
            .join(Urls)
            .where(Urls.id == alias_id, Clicks.clicked_at >= time)
            .group_by(cast(Clicks.clicked_at, Date))
            .order_by(cast(Clicks.clicked_at, Date))
        )
        return result.all()
