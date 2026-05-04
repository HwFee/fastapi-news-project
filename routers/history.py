from fastapi import APIRouter, Query, Depends, Path, Body
from sqlalchemy.ext.asyncio import AsyncSession

from crud.history import (
    history_add,
    get_history_list,
    get_history_count,
    history_delete,
    history_clear,
)
from config.db_conf import get_db
from models.user import User
from schemas.history import HistorySchema, HistoryListSchema
from schemas.response import ApiResponse, PageData
from utils.auth import get_current_user

router = APIRouter(prefix="/api/history", tags=["history"])


@router.post("/add", response_model=ApiResponse[HistorySchema])
async def add_history(
    news_id: int = Body(..., alias="newsId", embed=True),
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    history = await history_add(news_id, db, user)
    return {
        "code": 200,
        "message": "添加成功",
        "data": {
            "id": history.id,
            "userId": history.user_id,
            "newsId": history.news_id,
            "viewTime": history.view_time,
        },
    }


@router.get(
    "/list",
    response_model=ApiResponse[PageData[HistoryListSchema]],
    response_model_by_alias=True,
)
async def list_history(
    page: int = Query(1),
    page_size: int = Query(10, alias="pageSize", le=100),
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    rows = await get_history_list(page, page_size, db, user)
    total = await get_history_count(db, user)
    items = [
        HistoryListSchema(
            id=news.id,
            title=news.title,
            description=news.description,
            image=news.image,
            author=news.author,
            publish_time=news.publish_time,
            category_id=news.category_id,
            views=news.views,
            view_time=v_time,
        )
        for news, v_time in rows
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


@router.delete("/delete/{history_id}", response_model=ApiResponse)
async def delete_history(
    history_id: int = Path(...),
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    await history_delete(history_id, db, user)
    return {"code": 200, "message": "删除成功", "data": None}


@router.delete("/clear", response_model=ApiResponse)
async def clear_history(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    await history_clear(db, user)
    return {"code": 200, "message": "清空成功", "data": None}
