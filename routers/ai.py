from fastapi import APIRouter, Depends, Request
from fastapi.responses import StreamingResponse
from openai import AsyncOpenAI

from config import settings
from config.settings import settings
from models.user import User
from schemas.ai import AIGetSchema
from utils.auth import get_current_user
from utils.limiter import limiter
router=APIRouter(prefix="/api/ai",tags=["ai"])
_client=AsyncOpenAI(
    api_key=settings.ai_api_key,
    base_url=settings.ai_base_url,
)
@router.post("/chat")
@limiter.limit("10/minute")
async def ai_chat(
    _request: Request,
    body: AIGetSchema,
    _user: User = Depends(get_current_user),
):
    async def event_stream():
        stream = await _client.chat.completions.create(
            model=body.model or settings.ai_default_model,# type: ignore[call-arg]
            messages=[m.model_dump() for m in body.messages],
            stream=True,
        )
        async for chunk in stream:
            yield f"data: {chunk.model_dump_json()}\n\n"
        yield "data: [DONE]\n\n"

    return StreamingResponse(event_stream(), media_type="text/event-stream")

