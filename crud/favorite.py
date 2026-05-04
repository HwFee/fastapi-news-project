from datetime import datetime
from typing import Sequence

from sqlalchemy import select, func, delete
from sqlalchemy.engine import Row
from sqlalchemy.ext.asyncio import AsyncSession

from models.favorite import Favorite
from models.news import News
from models.user import User


async def get_favorite_check(
    news_id: int,
    db: AsyncSession,
    user: User,
) -> bool:
    favorite_db_check = await db.execute(
        select(Favorite).where(
            (Favorite.news_id == news_id) & (Favorite.user_id == user.id)
        )
    )
    return bool(favorite_db_check.scalar())


async def add_favorite_news(
    news_id: int,
    db: AsyncSession,
    user: User,
) -> Favorite:
    favorite = Favorite(news_id=news_id, user_id=user.id)
    db.add(favorite)
    await db.commit()
    await db.refresh(favorite)
    return favorite


async def delete_favorite_news(
    news_id: int,
    db: AsyncSession,
    user: User,
) -> None:
    result = await db.execute(
        select(Favorite).where(
            (Favorite.news_id == news_id) & (Favorite.user_id == user.id)
        )
    )
    favorite = result.scalar_one_or_none()
    if favorite is not None:
        await db.delete(favorite)
        await db.commit()


async def get_favorite_list(
    page: int,
    page_size: int,
    db: AsyncSession,
    user: User,
) -> Sequence[Row[tuple[News, datetime]]]:
    skip = (page - 1) * page_size
    result = await db.execute(
        select(News, Favorite.created_at)
        .join(Favorite, Favorite.news_id == News.id)
        .where(Favorite.user_id == user.id)
        .offset(skip)
        .limit(page_size)
    )
    return result.all()


async def get_favorite_count(db: AsyncSession, user: User) -> int:
    result = await db.execute(
        select(func.count()).select_from(Favorite).where(Favorite.user_id == user.id)
    )
    return result.scalar() or 0


async def clear_favorite_all(db: AsyncSession, user: User) -> None:
    await db.execute(delete(Favorite).where(Favorite.user_id == user.id))
    await db.commit()
