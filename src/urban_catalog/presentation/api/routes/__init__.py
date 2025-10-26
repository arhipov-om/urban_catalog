from fastapi import APIRouter

from .activity import router as activity_router
from .organisation import router as organisation_router

router = APIRouter(prefix="/api")

router.include_router(activity_router)
router.include_router(organisation_router)

__all__ = ("router",)