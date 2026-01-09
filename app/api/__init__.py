from fastapi import APIRouter

from .chat.views import router as chat_router

router: APIRouter = APIRouter()
router.include_router(router=chat_router, prefix='/chat')
