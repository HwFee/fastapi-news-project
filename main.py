import logging
from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException
from contextlib import asynccontextmanager
from config.settings import settings
from routers import news, favorite, history, user,ai
from utils.logger import setup_logging
from redis.asyncio import Redis
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware
from config.cache_conf import pool
from utils.limiter import limiter

# ---------- 启动日志 ----------
setup_logging("INFO")
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(_app: FastAPI):
    client = Redis(connection_pool=pool)
    try:
        await client.ping()  # type: ignore[misc]
        logger.info("Redis 连接正常")
    except Exception as e:
        logger.error(f"Redis 连接失败:{e}")
        raise
    finally:
        await client.close()
    yield


# ---------- 创建 app ----------
app = FastAPI(lifespan=lifespan)
app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)
app.add_middleware(
    CORSMiddleware,  # type: ignore[arg-type]
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------限流------------------


# ---------- 全局异常处理器 ----------
@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(_request: Request, exc: StarletteHTTPException):
    """所有 HTTPException(包括我们自己 raise 的)走这里,统一转成 ApiResponse 信封。"""
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "code": exc.status_code,
            "message": exc.detail,
            "data": None,
        },
    )


@app.exception_handler(RateLimitExceeded)
async def rate_limit_handler(_request: Request, exc: RateLimitExceeded) -> JSONResponse:
    return JSONResponse(
        status_code=429,
        content={
            "code": 429,
            "message": f"请求过于频繁,请稍后再试({exc.detail})",
            "data": None,
        },
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(_request: Request, exc: RequestValidationError):
    """Pydantic 参数校验失败(422),把第一条错误简化成单条 message。"""
    first_error = exc.errors()[0] if exc.errors() else {}
    loc = ".".join(str(x) for x in first_error.get("loc", []))
    msg = f"{loc}: {first_error.get('msg', '参数错误')}"
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "code": 422,
            "message": msg,
            "data": None,
        },
    )


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, _exc: Exception):
    """兜底:任何未捕获的异常都打 ERROR 日志 + 返回 500。"""
    logger.exception(
        "Unhandled error: %s %s",
        request.method,
        request.url.path,
    )
    return JSONResponse(
        status_code=500,
        content={
            "code": 500,
            "message": "服务器内部错误",
            "data": None,
        },
    )


# ---------- 注册路由 ----------
app.include_router(news.router)
app.include_router(favorite.router)
app.include_router(history.router)
app.include_router(user.router)
app.include_router(ai.router)

@app.get("/")
async def root():
    return {"message": "Hello World"}
