# ---------- key 生成函数 ----------


def news_detail(news_id: int) -> str:
    """单条新闻详情。"""
    return f"news:detail:{news_id}"


def news_list(category_id: int, page: int, page_size: int) -> str:
    """某分类的某一页列表。"""
    return f"news:list:{category_id}:{page}:{page_size}"


def news_list_pattern(category_id: int) -> str:
    """该分类所有列表页的通配符,用于批量失效。"""
    return f"news:list:{category_id}:*"


def news_categories() -> str:
    """新闻分类总表(全量,无分页)。"""
    return "news:categories"


def history_list(user_id: int) -> str:
    """某用户的全部历史(简化版,先不分页缓存)。"""
    return f"history:list:{user_id}"


# ---------- TTL 常量(秒) ----------

TTL_NEWS_DETAIL = 60 * 60  # 1 小时
TTL_NEWS_LIST = 30 * 60  # 30 分钟
TTL_NEWS_CATEGORIES = 60 * 60 * 2  # 2 小时
TTL_HISTORY_LIST = 60 * 60  # 1 小时
