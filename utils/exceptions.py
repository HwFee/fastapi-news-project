from fastapi import HTTPException


class BizError(HTTPException):
    """业务错误基类。"""

    pass


class NotFoundError(BizError):
    def __init__(self, detail: str = "资源不存在"):
        super().__init__(status_code=404, detail=detail)


class AuthError(BizError):
    def __init__(self, detail: str = "认证失败"):
        super().__init__(status_code=401, detail=detail)


class DuplicateError(BizError):
    def __init__(self, detail: str = "资源已存在"):
        super().__init__(status_code=409, detail=detail)
