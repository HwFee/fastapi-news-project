from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class FavoriteSchema(BaseModel):
    id: int
    userId: int
    newsId: int
    createTime: datetime


class FavoriteListSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str
    image: str
    author: str
    publish_time: datetime = Field(serialization_alias="publishTime")
    category_id: int = Field(serialization_alias="categoryId")
    views: int
    favorite_time: datetime = Field(serialization_alias="favoriteTime")
