from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from config.db_conf import get_db
from crud.news import (
    get_categories_list,
    get_news_list,
    get_news_count,
    get_news_detail,
    get_news_related,
)
from schemas.news import NewsCategorySchema, NewsSchema, NewsDetailSchema
from schemas.response import ApiResponse, PageData
from redis.asyncio import Redis
from config.cache_conf import get_redis
from utils import cache_keys
from utils.cach import cache_get_or_set

router = APIRouter(prefix="/api/news", tags=["news"])


@router.get("/categories", response_model=ApiResponse[list[NewsCategorySchema]])
async def list_categories(
    skip: int = Query(0, description="跳过的记录数"),
    limit: int = Query(100, description="返回的记录数"),
    db: AsyncSession = Depends(get_db),
    redis: Redis = Depends(get_redis),
):
    async def loader():
        categories = await get_categories_list(skip, limit, db)
        return [
            NewsCategorySchema.model_validate(c, from_attributes=True).model_dump()
            for c in categories
        ]

    categories_list = await cache_get_or_set(
        redis, cache_keys.news_categories(), loader, cache_keys.TTL_NEWS_CATEGORIES
    )
    return {"code": 200, "message": "获取分类列表成功", "data": categories_list}


@router.get("/list", response_model=ApiResponse[PageData[NewsSchema]])
async def list_news(
    category_id: int = Query(..., alias="categoryId"),
    page: int = Query(1),
    page_size: int = Query(10, alias="pageSize", le=100),
    db: AsyncSession = Depends(get_db),
):
    news_list = await get_news_list(category_id, page, page_size, db)
    total = await get_news_count(category_id, db)
    return {
        "code": 200,
        "message": "success",
        "data": {
            "list": news_list,
            "total": total,
            "hasMore": page_size * page < total,
        },
    }


@router.get("/detail", response_model=ApiResponse[NewsDetailSchema])
async def detail_news(news_id: int, db: AsyncSession = Depends(get_db)):
    news_detail = await get_news_detail(news_id, db)
    related_news_list = await get_news_related(news_id, db)
    return {
        "code": 200,
        "message": "success",
        "data": {
            "id": news_detail.id,
            "title": news_detail.title,
            "content": news_detail.content,
            "image": news_detail.image,
            "author": news_detail.author,
            "categoryId": news_detail.category_id,
            "views": news_detail.views,
            "publishTime": news_detail.publish_time,
            "relatedNews": related_news_list,
        },
    }
