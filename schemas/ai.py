from typing import Literal

from pydantic import BaseModel, Field


class MessageSchema(BaseModel):
    role:Literal["user", "assistant", "system"]
    content:str

class AIGetSchema(BaseModel):
    messages:list[MessageSchema]= Field(..., min_length=1)
    model: str | None = None

