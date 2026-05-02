from datetime import datetime

from sqlalchemy import String, Integer, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column

from .base import Base


class RelatedNews(Base):
    __tablename__ = "related_news"
    id:Mapped[int]=mapped_column(Integer,primary_key=True,autoincrement=True)
    news_id:Mapped[int]=mapped_column(Integer,comment="新闻 ID")
    related_news_id:Mapped[int]=mapped_column(Integer,comment="相关新闻 ID")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=func.now(), insert_default=func.now(),
                                                 comment="创建时间")
