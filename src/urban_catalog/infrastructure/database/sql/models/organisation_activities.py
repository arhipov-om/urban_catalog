from sqlalchemy import Column, ForeignKey, Table
from sqlalchemy.dialects.postgresql import UUID as SQL_UUID

from urban_catalog.infrastructure.database.sql.core import Base

organisation_activities = Table(
    "organisation_activities",
    Base.metadata,
    Column(
        "organisation_uid",
        SQL_UUID(as_uuid=True),
        ForeignKey("organisations.uid", ondelete="CASCADE"),
        primary_key=True,
    ),
    Column(
        "activity_uid",
        SQL_UUID(as_uuid=True),
        ForeignKey("activities.uid", ondelete="CASCADE"),
        primary_key=True,
    ),
)