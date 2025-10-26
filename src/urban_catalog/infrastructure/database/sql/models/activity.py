from typing import TYPE_CHECKING
from uuid import UUID

from sqlalchemy import UUID as SQL_UUID
from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..core import Base
from .mixins import UUIDMixin

if TYPE_CHECKING:
    from .organisation import OrganisationORM


class ActivityORM(Base, UUIDMixin):
    __tablename__ = "activities"
    __mapper_args__ = {"polymorphic_identity": "activity"}

    value: Mapped[str] = mapped_column(String, nullable=False)
    parent_uid: Mapped[UUID | None] = mapped_column(
        SQL_UUID(as_uuid=True),
        ForeignKey(
            "activities.uid",
            ondelete="CASCADE",
        ),
        nullable=True,
    )

    parent: Mapped["ActivityORM"] = relationship(
        remote_side="ActivityORM.uid", back_populates="children"
    )
    children: Mapped[list["ActivityORM"]] = relationship(
        back_populates="parent", cascade="all, delete-orphan"
    )

    organisations: Mapped[list["OrganisationORM"]] = relationship(
        "OrganisationORM",
        secondary="organisation_activities",
        back_populates="activities",
    )