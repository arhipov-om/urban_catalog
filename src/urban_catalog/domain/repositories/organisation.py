from abc import ABC, abstractmethod
from typing import Any
from uuid import UUID

from ..entities.organisation import Organisation


class OrganisationRepository(ABC):
    session: Any

    @abstractmethod
    async def create(self, new_organisation: Organisation) -> Organisation:
        pass

    @abstractmethod
    async def get_organizations(
        self,
        uuid: UUID | None = None,
        name: str | None = None,
        activity_value: str | None = None,
        building_uid: UUID | None = None,
    ) -> list[Organisation]:
        pass

    @abstractmethod
    async def get_organizations_by_geo(
        self,
        center_lat: float,
        center_lon: float,
        width_m: float | None,
        height_m: float | None,
        radius_m: float | None,
    ) -> list[Organisation]:
        pass

    @abstractmethod
    async def commit(self):
        pass