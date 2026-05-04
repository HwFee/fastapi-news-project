from sqlalchemy import Integer, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
from .base import Base


class History(Base):
    __tablename__ = "history"
    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True, comment="历史记录 ID"
    )
    user_id: Mapped[int] = mapped_column(Integer, index=True, comment="用户 ID")
    news_id: Mapped[int] = mapped_column(Integer, index=True, comment="新闻 ID")
    view_time: Mapped[datetime] = mapped_column(
        DateTime,
        index=True,
        default=func.now(),
        insert_default=func.now(),
        comment="浏览时间",
    )
