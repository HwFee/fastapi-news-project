from pydantic import BaseModel, Field


# ---------- 请求体 ----------
class RegisterSchema(BaseModel):
    username: str = Field(..., min_length=2, max_length=50, description="用户名")
    password: str = Field(..., min_length=6, max_length=50, description="密码")


class LoginSchema(BaseModel):
    username: str
    password: str


class UpdateUserSchema(BaseModel):
    nickname: str | None = Field(None, description="昵称")
    avatar: str | None = Field(None, description="头像")
    gender: str | None = Field(None, description="性别")
    bio: str | None = Field(None, description="个人简介")
    phone: str | None = Field(None, description="联系方式")


class UpdatePasswordSchema(BaseModel):
    oldPassword: str = Field(..., min_length=6, max_length=50, description="当前密码")
    newPassword: str = Field(..., min_length=6, max_length=50, description="新密码")


# ---------- 响应体 ----------
class UserAuthInfoSchema(BaseModel):
    id: int
    username: str
    nickname: str | None = None
    avatar: str | None = None
    bio: str


class UserInfoSchema(BaseModel):
    id: int
    username: str
    nickname: str | None = None
    avatar: str | None = None
    gender: str
    bio: str


class UserSchema(BaseModel):
    token: str
    userInfo: UserAuthInfoSchema
