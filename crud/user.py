from sqlalchemy import select, delete
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from schemas.user import (
    RegisterSchema,
    LoginSchema,
    UpdateUserSchema,
    UpdatePasswordSchema,
)
from utils.auth import generate_token, get_token_expiry, hash_password, verify_password
from utils.exceptions import NotFoundError, AuthError, DuplicateError
from models.user import User, UserToken


async def user_register(
    register_data: RegisterSchema,
    db: AsyncSession,
) -> tuple[str, User]:
    hashed_password = hash_password(register_data.password)
    new_user = User(username=register_data.username, password=hashed_password)
    db.add(new_user)
    try:
        await db.flush()
    except IntegrityError:
        await db.rollback()
        raise DuplicateError("用户已经存在")
    token = generate_token()
    expires_at = get_token_expiry()
    new_token = UserToken(user_id=new_user.id, token=token, expires_at=expires_at)
    db.add(new_token)
    await db.commit()
    await db.refresh(new_user)
    return token, new_user


async def user_login(
    login_data: LoginSchema,
    db: AsyncSession,
) -> tuple[str, User]:
    result = await db.execute(select(User).where(User.username == login_data.username))
    user = result.scalar_one_or_none()
    if user is None:
        raise NotFoundError("该用户不存在")
    is_checked = verify_password(login_data.password, user.password)
    if is_checked is False:
        raise AuthError("密码错误")
    await db.execute(delete(UserToken).where(UserToken.user_id == user.id))
    token = generate_token()
    expires_at = get_token_expiry()
    new_token = UserToken(token=token, expires_at=expires_at, user_id=user.id)
    db.add(new_token)
    await db.commit()
    await db.refresh(user)
    return token, user


async def user_update(
    user: User,
    update_data: UpdateUserSchema,
    db: AsyncSession,
) -> User:
    update_dict = update_data.model_dump(exclude_unset=True)
    for key, value in update_dict.items():
        setattr(user, key, value)
    await db.commit()
    await db.refresh(user)
    return user


async def password_update(
    password: UpdatePasswordSchema,
    user: User,
    db: AsyncSession,
) -> None:
    is_checked = verify_password(password.oldPassword, user.password)
    if is_checked is False:
        raise AuthError("密码错误")
    hashed_password = hash_password(password.newPassword)
    user.password = hashed_password
    await db.execute(delete(UserToken).where(UserToken.user_id == user.id))
    await db.commit()
