from fastapi import APIRouter, Depends, HTTPException

from urban_catalog.application.services.activity import ActivityError, ActivityService
from urban_catalog.presentation.api.db_depends import (
    get_activity_service,
)
from urban_catalog.presentation.api.schemas.activity import ActivityCreate

router = APIRouter(prefix="/activities", tags=["activities"])


@router.post("/", response_model=ActivityCreate)
async def create_activity(
    payload: ActivityCreate, service: ActivityService = Depends(get_activity_service)
):
    try:
        await service.create_activity(
            value=payload.value, parent_value=payload.parent_value
        )
    except ActivityError as e:
        raise HTTPException(status_code=400, detail=str(e))

    return payload
