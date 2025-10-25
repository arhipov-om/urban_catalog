from dataclasses import dataclass

from urban_catalog.domain.entities.activity import Activity
from urban_catalog.domain.entities.building import Building


@dataclass
class Organisation:
    """Domain organisation"""
    name: str
    telephone_numbers: list[str]
    building: Building
    activities: Activity

