import uuid
from dataclasses import dataclass
from uuid import UUID

from urban_catalog.domain.entities.activity import Activity
from urban_catalog.domain.entities.building import Building

def activity_to_dict(activity: Activity) -> dict:
    return {
        "uid": str(activity.uid),
        "value": activity.value,
        "parent_uid": str(activity.parent_uid) if activity.parent_uid else None,
        "children": [activity_to_dict(child) for child in activity.children],
    }

@dataclass
class Organisation:
    """Domain organisation"""

    uid: UUID
    name: str
    telephone_numbers: list[str]
    building: Building
    activities: list[Activity]

    @classmethod
    def create(
        cls,
        name: str,
        telephone_numbers: list[str],
        building: Building,
        activities: list[Activity],
    ):
        return cls(
            uid=uuid.uuid4(),
            name=name,
            telephone_numbers=telephone_numbers,
            building=building,
            activities=activities,
        )

    def to_dict(self) -> dict:
        return {
            "uid": str(self.uid),
            "name": self.name,
            "telephone_numbers": self.telephone_numbers,
            "building": {
                "uid": str(self.building.uid),
                "address": self.building.address,
                "coordinates": {
                    "latitude": self.building.coordinates.latitude,
                    "longitude": self.building.coordinates.longitude,
                },
            },
                    "activities": [activity_to_dict(a) for a in self.activities],
        }
