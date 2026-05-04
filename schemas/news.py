from datetime import datetime

from pydantic import BaseModel


class NewsCategorySchema(BaseModel):
    id: int
    name: str
    sort_order: int


class NewsSchema(BaseModel):
    id: int
    title: str
    description: str
    content: str
    image: str | None = None
    author: str | None = None
    category_id: int
    views: int
    publish_time: datetime


class RelatedNewsSchema(BaseModel):
    id: int
    title: str
    image: str | None = None


class NewsDetailSchema(BaseModel):
    id: int
    title: str
    content: str
    image: str | None = None
    author: str | None = None
    categoryId: int
    views: int
    publishTime: datetime
    relatedNews: list[RelatedNewsSchema]
