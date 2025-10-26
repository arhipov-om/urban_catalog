from __future__ import annotations

import uuid
from dataclasses import dataclass
from uuid import UUID

from urban_catalog.domain.value_objects import Coordinates


@dataclass
class Building:
    """Domain building"""

    uid: UUID
    address: str
    coordinates: Coordinates

    @classmethod
    def create(cls, address: str, coordinates: dict, **kwargs) -> Building:
        return cls(
            uid=uuid.uuid4(),
            address=address,
            coordinates=Coordinates(**coordinates),
        )
