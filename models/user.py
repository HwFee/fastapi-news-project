from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Text, Integer, DateTime, func
from .base import Base, TimestampMixin
from datetime import datetime


class User(Base, TimestampMixin):
    __tablename__ = "user"
    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, comment="用户 ID", autoincrement=True
    )
    username: Mapped[str] = mapped_column(String(255), comment="用户名", unique=True)
    password: Mapped[str] = mapped_column(String(255), comment="密码")
    nickname: Mapped[str] = mapped_column(String(255), nullable=True, comment="昵称")
    avatar: Mapped[str] = mapped_column(String(255), nullable=True, comment="头像")
    gender: Mapped[str] = mapped_column(
        String(255), default="unknown", insert_default="unknown", comment="性别"
    )
    bio: Mapped[str] = mapped_column(
        Text,
        default="这个人很懒，什么都没留下",
        insert_default="这个人很懒，什么都没留下",
        comment="个人简介",
    )
    phone: Mapped[str] = mapped_column(
        String(255), nullable=True, unique=True, comment="电话号码"
    )


class UserToken(Base):
    __tablename__ = "user_token"
    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True, comment="Token ID"
    )
    user_id: Mapped[int] = mapped_column(Integer, index=True, comment="用户 ID")
    token: Mapped[str] = mapped_column(String(255), comment="Token", unique=True)
    expires_at: Mapped[datetime] = mapped_column(DateTime, comment="过期时间")
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=func.now(), insert_default=func.now(), comment="创建时间"
    )
