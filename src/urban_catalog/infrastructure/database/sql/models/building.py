from typing import TYPE_CHECKING

from geoalchemy2 import Geometry
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..core import Base
from .mixins import UUIDMixin

if TYPE_CHECKING:
    from .organisation import OrganisationORM


class BuildingORM(Base, UUIDMixin):
    __tablename__ = "buildings"

    address: Mapped[str] = mapped_column(String, nullable=False)
    coordinates: Mapped[object] = mapped_column(
        Geometry(geometry_type="POINT", srid=4326), nullable=False
    )

    organisations: Mapped[list["OrganisationORM"]] = relationship(
        back_populates="building",
        cascade="all, delete-orphan",
    )
