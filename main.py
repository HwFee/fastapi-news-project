from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import news,favorite

app = FastAPI()

origins = [
    "http://localhost:5173",
    "http://localhost:3000",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,  # type: ignore[arg-type]
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(news.router)
app.include_router(favorite.router)


@app.get("/")
async def root():
    return {"message": "Hello World"}