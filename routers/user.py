from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from config.db_conf import get_db
from crud.user import user_register, user_login, user_update, password_update
from models.user import User
from schemas.response import ApiResponse
from schemas.user import (
    UserSchema,
    RegisterSchema,
    LoginSchema,
    UserInfoSchema,
    UpdateUserSchema,
    UpdatePasswordSchema,
)
from utils.auth import get_current_user

router = APIRouter(prefix="/api/user", tags=["user"])


@router.post("/register", response_model=ApiResponse[UserSchema])
async def register_user(
    register_data: RegisterSchema, db: AsyncSession = Depends(get_db)
):
    token, new_user = await user_register(register_data, db)
    return {
        "code": 200,
        "message": "注册成功",
        "data": {"token": token, "userInfo": new_user},
    }


@router.post("/login", response_model=ApiResponse[UserSchema])
async def login_user(login_data: LoginSchema, db: AsyncSession = Depends(get_db)):
    token, user = await user_login(login_data, db)
    return {
        "code": 200,
        "message": "登录成功",
        "data": {"token": token, "userInfo": user},
    }


@router.get("/info", response_model=ApiResponse[UserInfoSchema])
async def info_get(user_info: User = Depends(get_current_user)):
    return {"code": 200, "message": "success", "data": user_info}


@router.put("/update", response_model=ApiResponse[UserInfoSchema])
async def update_user(
    update_data: UpdateUserSchema,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    updated_user = await user_update(user, update_data, db)
    return {"code": 200, "message": "success", "data": updated_user}


@router.put("/password", response_model=ApiResponse)
async def update_password(
    password: UpdatePasswordSchema,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    await password_update(password, user, db)
    return {"code": 200, "message": "密码修改成功", "data": None}
