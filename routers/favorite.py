from fastapi import  APIRouter,Depends,Query
from sqlalchemy.ext.asyncio import AsyncSession
from crud.favorite import get_favorite_check,add_favorite_news
from config.db_conf import get_db
from schemas.favorite import FavoriteSchema
from schemas.response import ApiResponse
router=APIRouter(prefix="/api/favorite",tags=["favorite"])
@router.get("/check",response_model=ApiResponse)
async def check_favorite(newsId:int,db:AsyncSession=Depends(get_db)):
    is_favorite= await  get_favorite_check(newsId,db)
    return {
        "code": 200,
        "message": "success",
        "data": {
            "isFavorite": is_favorite
        }
    }
@router.post("/add",response_model=ApiResponse[FavoriteSchema])
async def add_favorite(newsId:int,db:AsyncSession=Depends(get_db)):
    favorite=await add_favorite_news(newsId,db)
    return {
        "code":200,
        "message": "收藏成功",
        "data": {
            "id": favorite.id,
            "userId": favorite.user_id,
            "newsId": favorite.news_id,
            "createTime": favorite.created_at
        }
    }