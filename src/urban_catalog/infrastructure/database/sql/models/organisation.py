from typing import TYPE_CHECKING
from uuid import UUID

from sqlalchemy import JSON, ForeignKey, String
from sqlalchemy import UUID as SQL_UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..core import Base
from .mixins import UUIDMixin

if TYPE_CHECKING:
    from .activity import ActivityORM
    from .building import BuildingORM


class OrganisationORM(Base, UUIDMixin):
    __tablename__ = "organisations"

    name: Mapped[str] = mapped_column(String, nullable=False, index=True)
    telephone_numbers: Mapped[list[str]] = mapped_column(JSON, nullable=True)

    building_uid: Mapped[UUID] = mapped_column(
        SQL_UUID(as_uuid=True),
        ForeignKey("buildings.uid", ondelete="CASCADE"),
        nullable=False,
    )


    building: Mapped["BuildingORM"] = relationship(back_populates="organisations")
    activities: Mapped[list["ActivityORM"]] = relationship(
        "ActivityORM",
        secondary="organisation_activities",
        back_populates="organisations",
    )
    