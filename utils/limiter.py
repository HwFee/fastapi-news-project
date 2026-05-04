# utils/limiter.py
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(
    key_func=get_remote_address,  # 默认按客户端 IP 限流
    default_limits=["200/minute"],  # 全局兜底:每 IP 每分钟 200 次
)
