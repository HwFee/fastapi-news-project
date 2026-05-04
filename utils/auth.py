import uuid
from datetime import datetime, timedelta

import bcrypt
from fastapi import Depends, Header
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from config.db_conf import get_db
from config.settings import settings
from models.user import UserToken, User
from utils.exceptions import AuthError


def generate_token():
    return uuid.uuid4().hex


def get_token_expiry():
    return datetime.now() + timedelta(days=settings.token_expire_days)


def hash_password(password: str):
    password_bytes = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed_password_bytes = bcrypt.hashpw(password_bytes, salt)
    return hashed_password_bytes.decode("utf-8")


def verify_password(plain_password, hashed_password):
    plain_password_bytes = plain_password.encode("utf-8")
    hashed_password_bytes = hashed_password.encode("utf-8")
    return bcrypt.checkpw(plain_password_bytes, hashed_password_bytes)


async def get_current_user(
    authorization: str = Header(..., description="用户认证令牌"),
    db: AsyncSession = Depends(get_db),
):
    token = (
        authorization[len("Bearer ") :]
        if authorization.startswith("Bearer ")
        else authorization
    )
    result = await db.execute(select(UserToken).where(UserToken.token == token))
    token_record = result.scalar_one_or_none()
    if token_record is None:
        raise AuthError("无效的令牌")
    if token_record.expires_at < datetime.now():
        raise AuthError("令牌已过期，请重新登录")
    result_user = await db.execute(select(User).where(User.id == token_record.user_id))
    user = result_user.scalar_one()
    return user
