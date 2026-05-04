# Code Review 报告

> **审查时间**:2026-05-03(2026-05-04 复核更新)
> **审查范围**:NewsProject 后端(Python / FastAPI / SQLAlchemy 异步)
> **本次更新**:对照实际代码,删除已讨论细节,保留未实现项 + 教程

---

## 一、修复状态对照

### ✅ 已修复

| 问题 | 文件 | 状态 |
|------|------|------|
| 数据库密码硬编码 | `config/db_conf.py` | ✅ 改为 `os.environ["DATABASE_URL"]` + `.env` |
| `get_db` 每个请求都 commit | `config/db_conf.py` | ✅ 去掉 commit,只在异常时 rollback |
| 强制 `Bearer ` 前缀导致 401 | `utils/auth.py` | ✅ 兼容带/不带 Bearer 两种格式 |
| `auth.py` 重复 import | `utils/auth.py` | ✅ 已合并 |
| `favorite/add` `Body(...)` 无 `embed=True` 导致 422 | `routers/favorite.py` | ✅ 加 `embed=True` |
| `history/add` 同上 | `routers/history.py` | ✅ 加 `embed=True` |
| `delete_favorite_news` 没 `await db.delete()` 删除不生效 | `crud/favorite.py` | ✅ 已加 await |
| `favorite/list` 路由用属性访问 dict 报 500 | `routers/favorite.py` | ✅ 改为下标访问 |
| `history/list` 同上 | `routers/history.py` | ✅ 改为下标访问 |
| `get_news_detail` 找不到时 500 | `crud/news.py` | ✅ 改用 `scalar_one_or_none()` + raise 404 |
| 注册并发竞态 → 500 | `crud/user.py` | ✅ 改为 try `flush()` + 捕 `IntegrityError` 转 409 |
| 3.4 配置散乱 | `config/settings.py`, `.env`, `db_conf.py`, `main.py`, `auth.py` | ✅ pydantic-settings 集中管理,代码全走 `settings.xxx` |
| 3.1 项目 0 行 logging | `utils/logger.py`, `main.py` | ✅ `setup_logging()` + StreamHandler;SQL 日志降到 WARNING |
| 3.2 响应不符合 ApiResponse 信封 | `main.py`, `utils/exceptions.py` | ✅ 三个全局 handler:`HTTPException` / `RequestValidationError` / 兜底 `Exception`;新增 `BizError`/`NotFoundError`/`AuthError`/`DuplicateError` |
| `crud/news.py`、`crud/user.py`、`utils/auth.py` 直接 raise `HTTPException` | 同上 | ✅ 改用 `BizError` 子类(状态码:`409 Duplicate`/`404 NotFound`/`401 AuthError`)|

---

## 二、未修复 / 待处理

### 🔴 CRITICAL

| 编号 | 问题 | 文件 | 一句话说明 |
|------|------|------|-----------|
| 1.2 | AI Chat API Key 泄露在前端 | `fronted/xwzx-news/src/config/api.js` | 阿里云 key 进了前端 bundle,F12 可见;**这把 key 视为已泄露,需要去阿里云作废重发**,并改成后端代理(见 API 文档 AI 模块) |

### 🟠 HIGH

> 本节问题已全部修复或确认非问题,详见 §一·已修复 与 §一·复核后确认非问题。

### ⚪ 复核后确认非问题(原报告 2.2 / 2.3 / 2.4 / 2.5 / 2.6 / 3.3 / 3.9)

| 原编号 | 报告判断 | 复核结论 |
|--------|----------|----------|
| 2.2 | 详情没累加 views | views 字段只是占位演示数据,**没有真做"浏览量"这个功能**,数值固定不变是预期行为,不是 bug |
| 2.3 | `delete_favorite` 记录不存在时静默成功 | 删除是幂等操作,"目标已不存在"和"刚被删除"对客户端来说效果一致,无实际影响,无需 404 |
| 2.4(NULL 部分) | `gender`/`bio` 在 schema 必填,DB 可能 NULL | 模型上有 `default="unknown"` / `default="这个人很懒…"` + `insert_default`,**注册时一定写入默认值,不会出现 NULL**,schema 保持必填即可 |
| 2.5 | 改密码把当前 token 也删了 → 用户被踢 | **这就是预期行为**:改密之后强制重新登录,是安全策略(防止凭据泄露后老 session 继续有效) |
| 2.6 | 登录会删该用户**所有**老 token | **这就是预期行为**:每次登录只保留最新 token,避免库里堆积过期/多余 token,等同于"单设备登录"策略 |
| 3.3 | 命名风格三套混用 | **决定保持现状**:前端已经按"每个接口特定字段名"的模式写好了(部分接口要 snake、部分要 camel),后端统一改 camelCase 反而要改前端,得不偿失。新增接口时**字段名以前端需要的为准**,逐个对齐即可 |
| 3.9 | `page` 没有 `ge=1` 校验 | 前端不会传负数或 0,且参数从 Query 取本身就走了 int 转换,实际场景不会被触发,无需加校验 |

### 🟡 MEDIUM

| 编号 | 问题 | 备注 |
|------|------|------|
| 3.5 | 无单元测试,`tests/` 目录不存在 | pytest + httpx.AsyncClient,目标 80%+ |
| 3.6 | CRUD 层类型注解残缺,参数命名 camelCase 混 snake | 统一 snake_case + 类型注解 |
| 3.7 | `n.__dict__` 取 ORM 字段(会带 `_sa_instance_state` 噪声) | 用 `from_attributes=True` 让 Pydantic 直读 |
| 3.8 | 登录 / 注册 / AI 接口无限流 | `slowapi` 装上 |

### 🟢 LOW(顺手修)

| 编号 | 问题 | 文件 |
|------|------|------|
| 4.1 | 拼写错误 `UpdateUserShema` → `UpdateUserSchema` | `schemas/user.py:15`(全局替换) |
| 4.2 | bio 默认值"这个人很懒…"硬编码进 DB,应在前端展示层做 | `models/user.py:21` |
| 4.3 | API 文档认证方式描述需更新(已支持 `Bearer` 和裸 token 两种) | `docs/API接口规范文档.md` |
| 4.4 | `routers/news.py:45` 参数名 `id` 遮蔽内置函数 | 改 `news_id` |

---

## 三、设计文档承诺 vs 实现差距

| 设计承诺 | 现状 | 备注 |
|----------|------|------|
| Redis 缓存系统 | 未安装,代码 0 行 | 见 §四 教程 |
| `config/cache_conf.py` 缓存配置 | 文件存在但只有 `import os` | 见 §四 |
| 详情 1h / 列表 30min / 分类 2h / 历史 1h 缓存 | 全部直查 DB | 见 §四 |
| "缓存失效而非主动更新" 策略 | 无 | 见 §四 |
| `utils/` 工具函数 | 只有 `auth.py` | 缺 logger / cache helper |
| 合理的数据库索引 | 模型里**零** index 声明 | 见 §五 |
| 统一错误处理机制 | 无全局 exception handler | 见 §四 |
| 令牌有效期 7 天 | ✅ 已实现 | — |
| 异步数据库操作 | ✅ 已实现 | — |
| bcrypt 加密 | ✅ 已实现 | — |

---

## 四、Redis 缓存实现教程

> 目标:按设计文档把 Redis 缓存接入,详情 / 列表 / 分类 / 历史四类热点数据走缓存,数据更新时主动失效。

### 4.1 安装依赖

```bash
pip install "redis>=5.0"
```

`redis-py` 5.x 自带 `redis.asyncio` 子模块,**不需要再装老的 `aioredis`**(已被合并)。Windows 服务端用 Memurai(Redis 协议兼容),客户端无需改动。

### 4.2 缓存配置层 `config/cache_conf.py`

```python
# config/cache_conf.py
import os
from redis.asyncio import Redis, ConnectionPool

REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))
REDIS_DB = int(os.getenv("REDIS_DB", "0"))
REDIS_PASSWORD = os.getenv("REDIS_PASSWORD") or None

_pool = ConnectionPool(
    host=REDIS_HOST,
    port=REDIS_PORT,
    db=REDIS_DB,
    password=REDIS_PASSWORD,
    decode_responses=True,
    max_connections=50,
)


async def get_redis() -> Redis:
    """FastAPI 依赖项,在路由里 Depends 注入。"""
    client = Redis(connection_pool=_pool)
    try:
        yield client
    finally:
        await client.close()
```

> **为什么用连接池?** Redis 每次新建 TCP 连接成本不低。`ConnectionPool` 在进程级共享连接,所有请求复用,QPS 上来后差距明显。

### 4.3 缓存工具 `utils/cache.py`

封装通用的"读 → 没有则查 DB → 写回"流程,业务里只调一个函数。

```python
# utils/cache.py
import json
from datetime import datetime, date
from typing import Any, Awaitable, Callable
from redis.asyncio import Redis


def _default_serializer(obj: Any) -> Any:
    if isinstance(obj, (datetime, date)):
        return obj.isoformat()
    raise TypeError(f"不可序列化的类型: {type(obj)}")


async def cache_get_or_set(
    redis: Redis,
    key: str,
    loader: Callable[[], Awaitable[Any]],
    ttl: int,
) -> Any:
    """1. 读 redis 命中即返;2. 没命中调 loader 查 DB;3. 写回 redis。"""
    cached = await redis.get(key)
    if cached is not None:
        return json.loads(cached)

    fresh = await loader()
    await redis.set(
        key,
        json.dumps(fresh, default=_default_serializer, ensure_ascii=False),
        ex=ttl,
    )
    return fresh


async def cache_invalidate(redis: Redis, *keys: str) -> None:
    if keys:
        await redis.delete(*keys)


async def cache_invalidate_pattern(redis: Redis, pattern: str) -> None:
    """按模式批量失效。用 SCAN 而不是 KEYS,避免阻塞主线程。"""
    async for key in redis.scan_iter(match=pattern, count=200):
        await redis.delete(key)
```

### 4.4 缓存键规范 `utils/cache_keys.py`

```python
# utils/cache_keys.py
def news_detail(news_id: int) -> str:
    return f"news:detail:{news_id}"

def news_list(category_id: int, page: int, size: int) -> str:
    return f"news:list:{category_id}:{page}:{size}"

def news_list_pattern(category_id: int) -> str:
    return f"news:list:{category_id}:*"

def news_categories() -> str:
    return "news:categories"

def history_list(user_id: int) -> str:
    return f"history:list:{user_id}"


# TTL 集中管理(秒)
TTL_NEWS_DETAIL = 60 * 60          # 1 小时
TTL_NEWS_LIST = 30 * 60            # 30 分钟
TTL_NEWS_CATEGORIES = 60 * 60 * 2  # 2 小时
TTL_HISTORY_LIST = 60 * 60         # 1 小时
```

### 4.5 接入新闻模块

#### 详情接口加缓存

```python
# routers/news.py
from redis.asyncio import Redis
from config.cache_conf import get_redis
from utils.cache import cache_get_or_set
from utils import cache_keys


@router.get("/detail", response_model=ApiResponse[NewsDetailSchema])
async def detail_news(
    id: int,
    db: AsyncSession = Depends(get_db),
    redis: Redis = Depends(get_redis),
):
    async def loader():
        news_detail = await get_news_detail(id, db)
        related = await get_news_related(id, db)
        return {
            "id": news_detail.id,
            "title": news_detail.title,
            "content": news_detail.content,
            "image": news_detail.image,
            "author": news_detail.author,
            "categoryId": news_detail.category_id,
            "views": news_detail.views,
            "publishTime": news_detail.publish_time,
            "relatedNews": [
                {"id": n.id, "title": n.title, "image": n.image} for n in related
            ],
        }

    data = await cache_get_or_set(
        redis,
        cache_keys.news_detail(id),
        loader,
        ttl=cache_keys.TTL_NEWS_DETAIL,
    )
    return {"code": 200, "message": "success", "data": data}
```

#### 列表 / 分类接口同样套路

把 `loader()` 包住 CRUD 调用,key 用 `cache_keys.news_list(...)` / `cache_keys.news_categories()`,TTL 选对应常量。

> **分类接口一个细节**:`skip/limit` 不拼进 key,因为分类总数很少,缓存全量更划算。如果分类多到要分页再拼。

### 4.6 失效策略(Cache-Aside Invalidation)

设计文档说"采用缓存失效而非主动更新"。意思是:**写库时不更新缓存,只删缓存**,下次读时再回填。

#### 浏览量自增 → 失效详情缓存

```python
# crud/news.py
async def get_news_detail(news_id, db):
    result = await db.execute(select(News).where(News.id == news_id))
    news_detail = result.scalar_one_or_none()
    if news_detail is None:
        raise HTTPException(status_code=404, detail="新闻不存在")
    news_detail.views += 1
    await db.commit()
    await db.refresh(news_detail)
    return news_detail
```

每次详情都自增 views → **缓存里的 views 会过期**。两种处理:

- **方案 A(推荐)**:接受短暂不一致,缓存继续返回旧 views,1 小时后自然刷新。前端展示"约 N 次浏览"即可。
- **方案 B(精确)**:把 views 单独放 Redis 计数器(`INCR news:views:{id}`),DB 定时回写。

#### 后台改新闻 → 失效相关缓存

```python
async def update_news(news_id: int, data: dict, db, redis: Redis):
    # ... 更新 DB ...
    await cache_invalidate(redis, cache_keys.news_detail(news_id))
    await cache_invalidate_pattern(
        redis, cache_keys.news_list_pattern(news.category_id)
    )
```

#### 用户访问历史 → 失效历史缓存

```python
# crud/history.py
async def history_add(news_id, db, user, redis: Redis):
    history = History(news_id=news_id, user_id=user.id)
    db.add(history)
    await db.commit()
    await db.refresh(history)
    await cache_invalidate(redis, cache_keys.history_list(user.id))
    return history
```

### 4.7 防"穿透 / 击穿 / 雪崩"

| 问题 | 含义 | 应对 |
|------|------|------|
| **缓存穿透** | 查不存在的 id,每次都打 DB | 给空结果也缓存(短 TTL,如 60s) |
| **缓存击穿** | 热 key 过期瞬间,大量请求并发 | 加分布式锁(`SET NX EX`)只让一个请求重建 |
| **缓存雪崩** | 大量 key 同时过期 | TTL 加随机抖动 |

```python
# 简单版穿透防护
async def cache_get_or_set(redis, key, loader, ttl):
    cached = await redis.get(key)
    if cached is not None:
        return None if cached == "__NONE__" else json.loads(cached)

    fresh = await loader()
    if fresh is None:
        await redis.set(key, "__NONE__", ex=60)
        return None

    await redis.set(key, json.dumps(fresh, default=_default_serializer), ex=ttl)
    return fresh


# 雪崩抖动
import random
ttl_jittered = ttl + random.randint(0, ttl // 10)
```

### 4.8 启动 ping 检查 `main.py`

```python
from contextlib import asynccontextmanager
from config.cache_conf import _pool
from redis.asyncio import Redis

@asynccontextmanager
async def lifespan(app: FastAPI):
    client = Redis(connection_pool=_pool)
    try:
        await client.ping()
    finally:
        await client.close()
    yield

app = FastAPI(lifespan=lifespan)
```

避免 Redis 没起来,运行时第一个请求才报错。

---

## 五、数据库索引优化

设计文档承诺"合理的数据库索引设计",但 ORM 模型里**零** `index=True`。当前所有 WHERE 都全表扫,数据量上来必崩。

### 5.1 必加索引列表

| 表 | 字段 | 类型 | 用途 |
|----|------|------|------|
| `user` | `username` | UNIQUE | ✅ 已隐式有 |
| `user_token` | `token` | UNIQUE | ✅ 已隐式有 |
| `user_token` | `user_id` | INDEX | 登录踢号 / 改密删 token |
| `user_token` | `expires_at` | INDEX | 后续定时清理过期 token |
| `news` | `category_id` | INDEX | 列表接口必走 |
| `news` | `(category_id, publish_time DESC)` | 复合 | 同分类按时间倒序 |
| `favorite` | `(user_id, news_id)` | UNIQUE 复合 | 防重复收藏 + 加速 check |
| `favorite` | `user_id` | INDEX | 列表 / 清空 |
| `history` | `(user_id, view_time DESC)` | 复合 | 列表按时间倒序 |
| `related_news` | `news_id` | INDEX | 详情拉关联新闻 |

### 5.2 SQLAlchemy 写法

```python
# models/favorite.py
from sqlalchemy import UniqueConstraint, Index

class Favorite(Base):
    __tablename__ = "favorite"
    __table_args__ = (
        UniqueConstraint("user_id", "news_id", name="uq_favorite_user_news"),
        Index("idx_favorite_user", "user_id"),
    )
    ...
```

```python
# models/news.py
class News(Base, TimestampMixin):
    __tablename__ = "news"
    __table_args__ = (
        Index("idx_news_category_time", "category_id", "publish_time"),
    )
    category_id: Mapped[int] = mapped_column(Integer, index=True, comment="分类 ID")
    ...
```

> **现存数据**:加索引后跑 `alembic` 迁移,或手动 `CREATE INDEX ...`。**不要**只靠 `Base.metadata.create_all()`,那只会建新表。

### 5.3 引入 Alembic 做迁移

```bash
pip install alembic
alembic init alembic
```

`alembic.ini` 改 `sqlalchemy.url`,`env.py` 里 import 你的 `Base.metadata`:

```python
from models.base import Base
target_metadata = Base.metadata
```

之后每次改 model:

```bash
alembic revision --autogenerate -m "add news indices"
alembic upgrade head
```

---

## 六、统一异常处理 & 响应封装

### 6.1 现状

业务里 `raise HTTPException(status_code=400, detail="...")`,FastAPI 默认返回 `{"detail": "..."}`,**不符合** `ApiResponse` 信封 `{code, message, data}`,前端要写两套解析。

### 6.2 注册全局异常处理器

```python
# main.py
from fastapi import Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException
import logging

logger = logging.getLogger(__name__)


@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"code": exc.status_code, "message": exc.detail, "data": None},
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    first = exc.errors()[0] if exc.errors() else {}
    msg = f"{'.'.join(str(x) for x in first.get('loc', []))}: {first.get('msg', '参数错误')}"
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={"code": 422, "message": msg, "data": None},
    )


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    logger.exception("Unhandled error: %s %s", request.method, request.url.path)
    return JSONResponse(
        status_code=500,
        content={"code": 500, "message": "服务器内部错误", "data": None},
    )
```

### 6.3 业务自定义异常

```python
# utils/exceptions.py
from fastapi import HTTPException

class BizError(HTTPException):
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
```

业务里:

```python
if user is None:
    raise NotFoundError("该用户不存在")
```

---

## 七、工程化基础设施

### 7.1 配置中心 `config/settings.py`

```python
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    # DB
    database_url: str

    # Redis
    redis_host: str = "localhost"
    redis_port: int = 6379
    redis_db: int = 0
    redis_password: str | None = None

    # AI
    ai_api_key: str
    ai_endpoint: str = "https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions"
    ai_default_model: str = "qwen3-max-preview"

    # Auth
    token_expire_days: int = 7

    # CORS
    cors_origins: list[str] = ["http://localhost:5173"]

settings = Settings()
```

`.env`:

```
DATABASE_URL=mysql+aiomysql://news_app:strong_pwd@localhost:3306/news_app?charset=utf8mb4
REDIS_HOST=localhost
REDIS_PORT=6379
AI_API_KEY=sk-xxxxxxx
```

`.gitignore` 加 `.env`,提交 `.env.example` 模板。

### 7.2 日志 `utils/logger.py`

```python
import logging
import sys

def setup_logging(level: str = "INFO") -> None:
    fmt = "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
    logging.basicConfig(
        level=level,
        format=fmt,
        handlers=[logging.StreamHandler(sys.stdout)],
    )
    logging.getLogger("sqlalchemy.engine").setLevel("WARNING")
```

`main.py` 启动时调一次 `setup_logging()`。

### 7.3 Docker Compose 一键起服务

```yaml
# docker-compose.yml
version: "3.9"
services:
  mysql:
    image: mysql:8
    environment:
      MYSQL_ROOT_PASSWORD: ${MYSQL_ROOT_PASSWORD}
      MYSQL_DATABASE: news_app
    ports: ["3306:3306"]
    volumes: [mysql-data:/var/lib/mysql]

  redis:
    image: redis:7-alpine
    ports: ["6379:6379"]
    volumes: [redis-data:/data]

  api:
    build: .
    depends_on: [mysql, redis]
    env_file: .env
    ports: ["8000:8000"]
    command: uvicorn main:app --host 0.0.0.0 --port 8000 --reload

volumes:
  mysql-data:
  redis-data:
```

`Dockerfile`:

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### 7.4 依赖管理 `requirements.txt`

目前没有 `requirements.txt` / `pyproject.toml`,新人完全没法搭环境。最少加:

```txt
fastapi>=0.115
uvicorn[standard]>=0.30
sqlalchemy>=2.0
aiomysql>=0.2
bcrypt>=4.0
pydantic>=2.0
pydantic-settings>=2.0
redis>=5.0
python-dotenv>=1.0
httpx>=0.27
slowapi>=0.1
```

---

## 八、最终路线图

按"先止血,再补功能,再上规范"的顺序:

### 第 1 周:止血
- [ ] §一·1.2 AI Key 重发并改后端代理
- [ ] §一·2.1 / 2.2 / 2.3 高发 bug
- [ ] §六 全局异常处理器统一 ApiResponse
- [ ] §七.1 引入 settings + 完善 `.env`
- [ ] §七.2 加日志

### 第 2 周:补设计文档承诺的功能
- [ ] §四 Redis 缓存(分类 → 列表 → 详情顺序接入)
- [ ] §五 加索引 + Alembic 迁移
- [ ] AI 模块后端代理(见 API 文档)

### 第 3-4 周:工程规范
- [ ] §一·3.3 Schema camelCase 自动转换重构
- [ ] §一·3.5 单元测试 80%+
- [ ] §一·3.8 限流(登录 / 注册 / AI)
- [ ] §七.3 Docker Compose

### 验收标准
- 所有接口响应符合 `ApiResponse` 格式
- 关键路径(详情、列表)QPS 提升 ≥ 5x(走缓存后)
- 未捕获异常 → ERROR 级日志 + 500 友好响应
- 新人 `docker-compose up` 一键起项目