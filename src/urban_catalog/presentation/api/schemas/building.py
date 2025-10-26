from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class Coordinates(BaseModel):
    """Value object for geographic coordinates"""

    latitude: float = Field(..., ge=-90, le=90, description="Широта")
    longitude: float = Field(..., ge=-180, le=180, description="Долгота")


class BuildingBase(BaseModel):
    address: str
    coordinates: Coordinates


class BuildingRead(BuildingBase):
    uid: UUID
    model_config = ConfigDict(from_attributes=True)


class BuildingCreate(BuildingBase):
    pass
