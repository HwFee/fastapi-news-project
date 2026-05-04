from fastapi import APIRouter, Depends, Query, Body
from sqlalchemy.ext.asyncio import AsyncSession

from crud.favorite import (
    get_favorite_check,
    add_favorite_news,
    delete_favorite_news,
    get_favorite_list,
    get_favorite_count,
    clear_favorite_all,
)
from config.db_conf import get_db
from models.user import User
from schemas.favorite import FavoriteSchema, FavoriteListSchema
from schemas.response import ApiResponse, PageData
from utils.auth import get_current_user

router = APIRouter(prefix="/api/favorite", tags=["favorite"])


@router.get("/check", response_model=ApiResponse)
async def check_favorite(
    news_id: int = Query(..., alias="newsId"),
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    is_favorite = await get_favorite_check(news_id, db, user)
    return {"code": 200, "message": "success", "data": {"isFavorite": is_favorite}}


@router.post("/add", response_model=ApiResponse[FavoriteSchema])
async def add_favorite(
    news_id: int = Body(..., alias="newsId", embed=True),
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    favorite = await add_favorite_news(news_id, db, user)
    return {
        "code": 200,
        "message": "收藏成功",
        "data": {
            "id": favorite.id,
            "userId": favorite.user_id,
            "newsId": favorite.news_id,
            "createTime": favorite.created_at,
        },
    }


@router.delete("/remove", response_model=ApiResponse)
async def remove_favorite(
    news_id: int = Query(..., alias="newsId"),
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    await delete_favorite_news(news_id, db, user)
    return {"code": 200, "message": "取消收藏成功", "data": None}


@router.get(
    "/list",
    response_model=ApiResponse[PageData[FavoriteListSchema]],
    response_model_by_alias=True,
)
async def list_favorite(
    page: int = Query(1),
    page_size: int = Query(10, alias="pageSize", le=100),
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    rows = await get_favorite_list(page, page_size, db, user)
    total = await get_favorite_count(db, user)
    items = [
        FavoriteListSchema(
            id=news.id,
            title=news.title,
            description=news.description,
            image=news.image,
            author=news.author,
            publish_time=news.publish_time,
            category_id=news.category_id,
            views=news.views,
            favorite_time=fav_time,
        )
        for news, fav_time in rows
    ]
    return {
        "code": 200,
        "message": "success",
        "data": {
            "list": items,
            "total": total,
            "hasMore": page * page_size < total,
        },
    }


@router.delete("/clear", response_model=ApiResponse)
async def clear_all_favorite(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    count = await get_favorite_count(db, user)
    await clear_favorite_all(db, user)
    return {"code": 200, "message": f"成功删除{count}条收藏记录", "data": None}
