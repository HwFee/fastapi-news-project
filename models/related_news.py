from datetime import datetime

from sqlalchemy import Integer, DateTime, func, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from .base import Base


class RelatedNews(Base):
    __tablename__ = "related_news"
    __table_args__ = (
        UniqueConstraint("news_id", "related_news_id", name="news_related_unique"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    news_id: Mapped[int] = mapped_column(Integer, index=True, comment="新闻 ID")
    related_news_id: Mapped[int] = mapped_column(
        Integer, index=True, comment="相关新闻 ID"
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=func.now(), insert_default=func.now(), comment="创建时间"
    )
