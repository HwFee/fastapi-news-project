from datetime import datetime

from pydantic import BaseModel

class FavoriteSchema(BaseModel):
    id:int
    userId:int
    newsId:int
    createTime: datetime