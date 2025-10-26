from __future__ import annotations

from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class ActivityBase(BaseModel):
    value: str = Field(..., description="Значение рода деятельности")
    parent_uid: UUID | None = Field(None, description="UID родительской активности")


class ActivityCreate(BaseModel):
    value: str = Field(..., description="Значение рода деятельности")
    parent_value: str | None = Field(None, description="Значение родительской активности")


class ActivityUpdate(BaseModel):
    value: str | None = None
    parent_uid: UUID | None = None


class ActivityRead(ActivityBase):
    uid: UUID
    children: list[ActivityRead] = Field(default_factory=list)

    model_config = ConfigDict(from_attributes=True, extra="ignore")


ActivityRead.model_rebuild()
