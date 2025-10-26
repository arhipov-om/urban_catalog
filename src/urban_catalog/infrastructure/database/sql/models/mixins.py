from uuid import UUID as TUUID

from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column


class UUIDMixin:
    uid: Mapped[TUUID] = mapped_column(
        UUID,
        primary_key=True,
        index=True,
    )
