from fastapi import APIRouter

from .chat.views import router as socket_router

router: APIRouter = APIRouter()
router.include_router(router=socket_router, prefix="/ws")
