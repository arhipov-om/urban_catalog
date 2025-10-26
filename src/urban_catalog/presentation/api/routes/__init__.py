from fastapi import APIRouter, Depends

from ..security import get_api_key
from .activity import router as activity_router
from .organisation import router as organisation_router

router = APIRouter(
    prefix="/api",
    dependencies=[
        # Depends(get_api_key),
    ],
)

router.include_router(activity_router)
router.include_router(organisation_router)

__all__ = ("router",)