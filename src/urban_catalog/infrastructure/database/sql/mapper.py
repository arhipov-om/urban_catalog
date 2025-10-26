from geoalchemy2.shape import to_shape
from sqlalchemy.exc import MissingGreenlet

from urban_catalog.domain.entities.activity import Activity
from urban_catalog.domain.entities.building import Building
from urban_catalog.domain.entities.organisation import Organisation
from urban_catalog.domain.value_objects import Coordinates
from urban_catalog.infrastructure.database.sql.models import (
    ActivityORM,
    OrganisationORM,
)


def tree_activities(activities: list[ActivityORM]) -> list[Activity]:
    def map_activity(a: ActivityORM) -> Activity:
        activity = Activity(
            uid=a.uid,
            value=a.value,
            parent_uid=a.parent_uid,
        )
        try:
            a.children
        except MissingGreenlet:
            return activity
        if a.children:
            for child_orm in a.children:
                child_activity = map_activity(child_orm)
                activity.children.append(child_activity)
        return activity

    return [map_activity(a) for a in activities]


def orm_to_domain(org_orm: OrganisationORM) -> Organisation:
    """Конвертация OrganisationORM в доменную Organisation с деревом активностей"""
    building_coords = to_shape(org_orm.building.coordinates)
    building_domain = Building(
        uid=org_orm.building.uid,
        address=org_orm.building.address,
        coordinates=Coordinates(
            latitude=building_coords.y, longitude=building_coords.x
        ),
    )
    building_activities = tree_activities(org_orm.activities)

    return Organisation(
        uid=org_orm.uid,
        name=org_orm.name,
        telephone_numbers=org_orm.telephone_numbers,
        building=building_domain,
        activities=building_activities,
    )
