from datetime import datetime

from sqlalchemy import String, Integer, DateTime, func, Text
from sqlalchemy.orm import Mapped, mapped_column

from .base import Base, TimestampMixin


class News(Base, TimestampMixin):
    __tablename__ = "news"
    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, comment="新闻 ID", autoincrement=True
    )
    title: Mapped[str] = mapped_column(String(255), comment="新闻标题")
    description: Mapped[str] = mapped_column(Text, comment="新闻简介")
    content: Mapped[str] = mapped_column(Text, comment="新闻内容")
    image: Mapped[str] = mapped_column(String(255), nullable=True, comment="新闻图片")
    author: Mapped[str] = mapped_column(String(255), nullable=True, comment="作者")
    category_id: Mapped[int] = mapped_column(Integer, index=True, comment="分类 ID")
    views: Mapped[int] = mapped_column(Integer, comment="观看人数")
    publish_time: Mapped[datetime] = mapped_column(
        DateTime, index=True, default=func.now(), insert_default=func.now()
    )
