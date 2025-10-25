from dataclasses import dataclass
from uuid import UUID

from urban_catalog.domain.value_objects import Coordinates


@dataclass
class Building:
    """Domain building"""
    uid: UUID
    name: str
    coordinates: Coordinates
