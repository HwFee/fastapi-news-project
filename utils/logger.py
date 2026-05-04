import logging
import sys  # 系统模块


def setup_logging(level: str = "INFO") -> None:
    """配置全局日志。在 main.py 启动时调用一次。"""
    fmt = "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
    logging.basicConfig(
        level=level,
        format=fmt,
        handlers=[logging.StreamHandler(sys.stdout)],  # 打印到终端
    )
    # SQLAlchemy 自带 SQL 日志默认是 INFO,会刷屏,只看 WARNING 以上
    logging.getLogger("sqlalchemy.engine").setLevel("WARNING")
