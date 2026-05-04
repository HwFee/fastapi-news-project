from typing import Sequence

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from models.news_category import NewsCategory
from models.news import News
from models.related_news import RelatedNews
from utils.exceptions import NotFoundError


async def get_categories_list(
    skip: int,
    limit: int,
    db: AsyncSession,
) -> Sequence[NewsCategory]:
    categories_list = await db.execute(select(NewsCategory).offset(skip).limit(limit))
    return categories_list.scalars().all()


async def get_news_list(
    category_id: int,
    page: int,
    page_size: int,
    db: AsyncSession,
) -> Sequence[News]:
    skip = (page - 1) * page_size
    news_list = await db.execute(
        select(News)
        .where(News.category_id == category_id)
        .offset(skip)
        .limit(page_size)
    )
    return news_list.scalars().all()


async def get_news_count(category_id: int, db: AsyncSession) -> int:
    db_count = await db.execute(
        select(func.count()).select_from(News).where(News.category_id == category_id)
    )
    return db_count.scalar() or 0


async def get_news_detail(news_id: int, db: AsyncSession) -> News:
    news_db_detail = await db.execute(select(News).where(News.id == news_id))
    news_detail = news_db_detail.scalar_one_or_none()
    if news_detail is None:
        raise NotFoundError("找不到该新闻")
    return news_detail


async def get_news_related(news_id: int, db: AsyncSession) -> Sequence[News]:
    news_related = await db.execute(
        select(RelatedNews).where(RelatedNews.news_id == news_id)
    )
    news_related_ids = {
        related.related_news_id for related in news_related.scalars().all()
    }
    news_db_content = await db.execute(
        select(News).where(News.id.in_(news_related_ids))
    )
    return news_db_content.scalars().all()
