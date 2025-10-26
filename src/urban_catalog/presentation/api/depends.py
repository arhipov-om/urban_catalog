from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from urban_catalog.application.services.activity import ActivityService
from urban_catalog.application.services.organisation import OrganisationService
from urban_catalog.domain.repositories.activity import ActivityRepository
from urban_catalog.domain.repositories.organisation import OrganisationRepository
from urban_catalog.infrastructure.database.sql.repositories.activity import (
    SQLActivityRepository,
)
from urban_catalog.infrastructure.database.sql.repositories.organisation import (
    SQLOrganisationRepository,
)


def get_session_stub():
    raise NotImplementedError


def get_organisation_repo(
    session: AsyncSession = Depends(get_session_stub),
) -> OrganisationRepository:
    return SQLOrganisationRepository(session)


def get_activity_repo(
    session: AsyncSession = Depends(get_session_stub),
) -> ActivityRepository:
    return SQLActivityRepository(session)


def get_activity_service(
    repo: ActivityRepository = Depends(get_activity_repo),
) -> ActivityService:
    return ActivityService(repo)


def get_organisation_service(
    repo: OrganisationRepository = Depends(get_organisation_repo),
    activity_service: ActivityService = Depends(get_activity_service),
) -> OrganisationService:
    return OrganisationService(
        organisation_repository=repo, activity_service=activity_service
    )
