from sqlalchemy import select
from models.favorite import Favorite

async  def get_favorite_check(newsId,db):
    favorite_db_check=await db.execute(select(Favorite).where(Favorite.news_id==newsId))
    favorite_check=bool(favorite_db_check.scalar())
    return favorite_check
async def add_favorite_news(newsId,db):
    favorite=Favorite(news_id=newsId)
    db.add(favorite)
    await  db.commit()
    return favorite