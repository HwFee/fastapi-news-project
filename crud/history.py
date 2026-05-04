from datetime import datetime
from typing import Sequence

from sqlalchemy import select, func, delete
from sqlalchemy.engine import Row
from sqlalchemy.ext.asyncio import AsyncSession

from models.history import History
from models.news import News
from models.user import User


async def history_add(
    news_id: int,
    db: AsyncSession,
    user: User,
) -> History:
    history = History(news_id=news_id, user_id=user.id)
    db.add(history)
    await db.commit()
    await db.refresh(history)
    return history


async def get_history_list(
    page: int,
    page_size: int,
    db: AsyncSession,
    user: User,
) -> Sequence[Row[tuple[News, datetime]]]:
    skip = (page - 1) * page_size
    result = await db.execute(
        select(News, History.view_time)
        .join(History, History.news_id == News.id)
        .where(History.user_id == user.id)
        .offset(skip)
        .limit(page_size)
    )
    return result.all()


async def get_history_count(db: AsyncSession, user: User) -> int:
    result = await db.execute(
        select(func.count()).select_from(History).where(History.user_id == user.id)
    )
    return result.scalar() or 0


async def history_delete(
    history_id: int,
    db: AsyncSession,
    user: User,
) -> None:
    result = await db.execute(
        select(History).where(
            (History.news_id == history_id) & (History.user_id == user.id)
        )
    )
    history = result.scalar_one_or_none()
    if history is not None:
        await db.delete(history)
        await db.commit()


async def history_clear(db: AsyncSession, user: User) -> None:
    await db.execute(delete(History).where(History.user_id == user.id))
    await db.commit()
