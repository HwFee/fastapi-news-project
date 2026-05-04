from sqlalchemy.ext.asyncio import async_sessionmaker, AsyncSession, create_async_engine


from config.settings import settings

# 创建异步连接引擎
async_engine = create_async_engine(settings.database_url, pool_size=10, max_overflow=20)
# 创建异步会话工厂
AsyncSessionLocal = async_sessionmaker(
    bind=async_engine, class_=AsyncSession, expire_on_commit=False
)


# 依赖项 用于获取数据库会话
async def get_db():
    async with AsyncSessionLocal() as session:  # 这个位置是维护了一个上下文，最后释放释放绘画的过程是需要 IO 操作的，然后所以这里用了异步
        try:
            yield session
        except Exception:
            await session.rollback()
            raise
