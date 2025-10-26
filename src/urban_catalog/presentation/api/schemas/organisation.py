from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from .activity import ActivityCreate, ActivityRead
from .building import BuildingCreate, BuildingRead


class OrganisationBase(BaseModel):
    name: str
    telephone_numbers: list[str]
    building: BuildingRead
    activities: list[ActivityRead]


class OrganisationRead(OrganisationBase):
    uid: UUID
    model_config = ConfigDict(from_attributes=True)


class OrganisationCreate(BaseModel):
    name: str
    telephone_numbers: list[str]
    building: BuildingCreate
    activities: list[ActivityCreate]


class OrganisationFilter(BaseModel):
    uuid: UUID | None = None
    name: str | None = None
    activity_value: str | None = None
    building_uid: UUID | None = None


class GeoFilter(BaseModel):
    center_lat: float = Field(..., ge=-90, le=90, description="Центральная широта")
    center_lon: float = Field(..., ge=-180, le=180, description="Центральная долгота")
    width_m: float | None = Field(None, gt=0, description="Ширина bbox в метрах")
    height_m: float | None = Field(None, gt=0, description="Высота bbox в метрах")
    radius_m: float | None = Field(None, gt=0, description="Радиус поиска в метрах")

