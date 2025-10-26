from abc import ABC, abstractmethod
from typing import Any
from uuid import UUID

from urban_catalog.domain.entities.activity import Activity


class ActivityRepository(ABC):
    session: Any

    @abstractmethod
    async def get_by_uid(self, uid: UUID) -> Activity | None:
        pass

    @abstractmethod
    async def get_by_value(self, value: str) -> Activity | None:
        pass

    @abstractmethod
    async def create(self, activity: Activity) -> Activity:
        pass

    @abstractmethod
    async def commit(self):
        pass
