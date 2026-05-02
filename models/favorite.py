from datetime import datetime

from sqlalchemy import  Integer, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column

from .base import Base


class Favorite(Base):
    __tablename__ = "favorite"
    id:Mapped[int]=mapped_column(Integer,primary_key=True,autoincrement=True)
    user_id:Mapped[int]=mapped_column(Integer,comment="用户 ID")
    news_id:Mapped[int]=mapped_column(Integer,comment="新闻 ID")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=func.now(), insert_default=func.now(),
                                                 comment="创建时间")
