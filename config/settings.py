from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """所有环境变量集中在这里。
    新增配置只要加字段,自动从 .env 读。
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # ---------- 数据库 ----------
    database_url: str

    # ---------- Redis ----------
    redis_host: str = "localhost"
    redis_port: int = 6379
    redis_db: int = 0
    redis_password: str | None = None

    # ---------- AI(DeepSeek,OpenAI 兼容协议) ----------
    ai_api_key: str | None = None
    ai_base_url: str = "https://api.deepseek.com"
    ai_default_model: str = "deepseek-v4-flash"

    # ---------- 认证 ----------
    token_expire_days: int = 7

    # ---------- CORS ----------
    # .env 里用 JSON 数组语法:CORS_ORIGINS=["http://a","http://b"]
    cors_origins: list[str] = [
        "http://localhost:5173",
        "http://localhost:3000",
        "http://127.0.0.1:5173",
    ]


settings = Settings()  # type: ignore[call-arg]
