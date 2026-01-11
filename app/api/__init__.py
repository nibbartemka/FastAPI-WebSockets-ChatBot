from fastapi import APIRouter

from .chat.views import router as socket_router
from .test.views import router as test_router

router: APIRouter = APIRouter()
router.include_router(router=socket_router, prefix="/ws")
router.include_router(router=test_router, prefix="/test", tags=["chat_test"])
