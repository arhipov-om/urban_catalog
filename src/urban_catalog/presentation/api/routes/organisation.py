from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from urban_catalog.application.services.organisation import OrganisationService
from urban_catalog.infrastructure.database.sql.repositories.organisation import (
    SQLOrganisationRepository,
)
from urban_catalog.presentation.api.db_depends import (
    get_organisation_service,
    get_session_stub,
)
from urban_catalog.presentation.api.schemas.organisation import (
    GeoFilter,
    OrganisationCreate,
    OrganisationRead,
    OrganizationFilter,
)

router = APIRouter(prefix="/organisations", tags=["organisations"])


@router.post(
    "/",
    response_model=OrganisationRead,
    status_code=status.HTTP_201_CREATED,
)
async def add_organisation(
    new_organisation: OrganisationCreate,
    service: OrganisationService = Depends(get_organisation_service),
):
    """Добавить новую организацию"""
    saved = await service.create_new_organisation(new_organisation.model_dump())
    return OrganisationRead(**saved)


@router.get("/")
async def get_organisations(
    filters: OrganizationFilter = Depends(),
    session: AsyncSession = Depends(get_session_stub),
):
    repo = SQLOrganisationRepository(session=session)
    if not any(
        [filters.uuid, filters.name, filters.activity_value, filters.building_uid]
    ):
        return []
    return await repo.get_organizations(
        uuid=filters.uuid,
        name=filters.name,
        activity_value=filters.activity_value,
        building_uid=filters.building_uid,
    )


@router.get("/geo", response_model=list[OrganisationRead])
async def get_organizations_by_geo(
    geo: GeoFilter = Depends(),
    session: AsyncSession = Depends(get_session_stub),
):
    repo = SQLOrganisationRepository(session=session)

    return await repo.get_organizations_by_geo(
        center_lat=geo.center_lat,
        center_lon=geo.center_lon,
        width_m=geo.width_m,
        height_m=geo.height_m,
        radius_m=geo.radius_m,
    )

