from fastapi import FastAPI
import uvicorn

from api import router as api_router

from config import settings


app = FastAPI()
app.include_router(api_router)

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=True,
    )
