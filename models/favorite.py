from datetime import datetime

from sqlalchemy import Integer, DateTime, func, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from .base import Base


class Favorite(Base):
    __tablename__ = "favorite"
    __table_args__ = (UniqueConstraint("user_id", "news_id", name="user_news_unique"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(Integer, index=True, comment="用户 ID")
    news_id: Mapped[int] = mapped_column(Integer, index=True, comment="新闻 ID")
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=func.now(), insert_default=func.now(), comment="创建时间"
    )
