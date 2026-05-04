from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column

from .base import Base, TimestampMixin


class NewsCategory(Base, TimestampMixin):
    __tablename__ = "news_category"
    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, comment="分类id", autoincrement=True
    )
    name: Mapped[str] = mapped_column(String(255), comment="分类名称")
    sort_order: Mapped[int] = mapped_column(Integer, comment="排序序号")
