from encodings.punycode import selective_find

from sqlalchemy import select, func
from models.news_category import NewsCategory
from models.news import News
from models.related_news import RelatedNews


async def get_categories_list(skip, limit, db):
    categories_list=await db.execute(select(NewsCategory).offset(skip).limit(limit))
    return categories_list.scalars().all()


async def get_news_list(category_id,page,pagesize,db):
    skip=(page-1)*pagesize
    news_list=await db.execute(select(News).offset(skip).limit(pagesize).where(News.category_id==category_id))
    return news_list.scalars().all()
async def get_news_count(category_id,db):
    news_list=await db.execute(select(func.count().select_from(News).where(News.category_id==category_id)))
    return len(news_list.scalars().all())
async def get_news_detail(news_id,db):
    news_db_detail=await db.execute(select(News).where(News.id==news_id))
    news_detail=news_db_detail.scalars().one()
    return news_detail
async def get_news_related(news_id,db):
    news_related=await db.execute(select(RelatedNews).where(RelatedNews.news_id==news_id))
    news_related_ids={related.related_news_id for related in news_related.scalars().all()}
    news_db_content=await db.execute(select(News).where(News.id.in_(news_related_ids)))
    news_content=news_db_content.scalars().all()
    return news_content
