from fastapi import  APIRouter,Depends,Query
from sqlalchemy.ext.asyncio import AsyncSession

from config.db_conf import get_db
from crud.news import get_categories_list,get_news_list,get_news_count,get_news_detail,get_news_related
from schemas.news import NewsCategorySchema, NewsSchema, NewsDetailSchema
from schemas.response import ApiResponse,PageData

router= APIRouter(prefix="/api/news",tags=["news"])

@router.get("/categories", response_model=ApiResponse[list[NewsCategorySchema]])
async def list_categories(skip:int=Query(0,description="跳过的记录数"),
                         limit:int=Query(100,description="返回的记录数"),
                         db:AsyncSession=Depends(get_db)):
    categories_list=await get_categories_list(skip,limit,db)
    return {
        "code":200,
        "message":"获取分类列表成功",
        "data":categories_list
    }

@router.get("/list",response_model=ApiResponse[PageData[NewsSchema]])
async def list_news(categoryId:int=Query(...),
                    page:int=Query(1),
                    pageSize:int=Query(10,le=100),db:AsyncSession=Depends(get_db)):
    news_list=await get_news_list(categoryId,page,pageSize,db)
    total=await get_news_count(categoryId, db)
    return  {
        "code": 200,
        "message": "success",
        "data": {
            "list":news_list,
            "total":total,
            "hasMore":pageSize*page<total
        }
    }
@router.get("/detail",response_model=ApiResponse[NewsDetailSchema])
async def detail_news(id:int,db:AsyncSession=Depends(get_db)):
    news_detail=await get_news_detail(id,db)
    related_news_list=await  get_news_related(id,db)
    return {
        "code": 200,
        "message": "success",
        "data": {
            "id": news_detail.id,
            "title": news_detail.title,
            "content": news_detail.content,
            "image": news_detail.image,
            "author": news_detail.author,
            "categoryId": news_detail.category_id,  # 注意：数据库 snake_case → 文档 camelCase
            "views": news_detail.views,
            "publishTime": news_detail.publish_time,
            "relatedNews":related_news_list
        }
    }