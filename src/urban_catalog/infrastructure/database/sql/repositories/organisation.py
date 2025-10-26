from math import cos, radians
from uuid import UUID

from geoalchemy2 import WKTElement
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import joinedload, selectinload

from urban_catalog.domain.entities.organisation import Organisation
from urban_catalog.domain.repositories.organisation import OrganisationRepository
from urban_catalog.infrastructure.database.sql.mapper import orm_to_domain
from urban_catalog.infrastructure.database.sql.models import (
    ActivityORM,
    BuildingORM,
    OrganisationORM,
    organisation_activities,
)


class SQLOrganisationRepository(OrganisationRepository):
    async def get_by_uid(self, uid: UUID) -> Organisation | None:
        pass

    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, new_organisation: Organisation) -> Organisation:
        point = WKTElement(
            f"POINT({new_organisation.building.coordinates.longitude} "
            f"{new_organisation.building.coordinates.latitude})",
            srid=4326,
        )

        existing_building = await self.session.scalar(
            select(BuildingORM).where(BuildingORM.coordinates == point)
        )

        if existing_building:
            building_orm = existing_building
        else:
            building_orm = BuildingORM(
                uid=new_organisation.building.uid,
                address=new_organisation.building.address,
                coordinates=point,
            )
            self.session.add(building_orm)

        activity_orms = []
        for a in new_organisation.activities:
            existing_activity = await self.session.scalar(
                select(ActivityORM).where(ActivityORM.value == a.value)
            )
            if existing_activity:
                activity_orms.append(existing_activity)
            else:
                new_activity = ActivityORM(
                    uid=a.uid,
                    value=a.value,
                    parent_uid=a.parent_uid,
                )
                self.session.add(new_activity)
                activity_orms.append(new_activity)

        org_orm = OrganisationORM(
            uid=new_organisation.uid,
            name=new_organisation.name,
            telephone_numbers=new_organisation.telephone_numbers,
            building_uid=building_orm.uid,
            activities=activity_orms,
        )
        self.session.add(org_orm)
        await self.session.flush()
        domain_org = orm_to_domain(org_orm)

        return domain_org

    async def _get_sub_activity_ids(self, activity_value: str) -> list[UUID]:
        base = select(ActivityORM.uid).where(ActivityORM.value.like(activity_value))
        sub_activities = base.cte(name="sub_activities", recursive=True)
        sub_activities = sub_activities.union_all(
            select(ActivityORM.uid).join(
                sub_activities, ActivityORM.parent_uid == sub_activities.c.uid
            )
        )
        result = await self.session.execute(select(sub_activities.c.uid))
        return [row[0] for row in result.all()]

    async def get_organisations(
        self,
        uuid: UUID | None = None,
        name: str | None = None,
        activity_value: str | None = None,
        building_uid: UUID | None = None,
    ) -> list[Organisation]:
        query = select(OrganisationORM).options(
            joinedload(OrganisationORM.building),
            selectinload(OrganisationORM.activities),
        )

        filters = []

        if uuid:
            filters.append(OrganisationORM.uid == uuid)

        if name:
            filters.append(OrganisationORM.name.ilike(f"%{name}%"))

        if activity_value:
            sub_ids = await self._get_sub_activity_ids(activity_value)
            query = query.join(
                organisation_activities,
                OrganisationORM.uid == organisation_activities.c.organisation_uid,
            )
            filters.append(organisation_activities.c.activity_uid.in_(sub_ids))

        if building_uid:
            filters.append(OrganisationORM.building_uid == building_uid)

        query = query.where(*filters)
        result = await self.session.scalars(query)
        orgs = result.all()
        return [orm_to_domain(o) for o in orgs]

    async def get_organisations_by_geo(
        self,
        center_lat: float,
        center_lon: float,
        width_m: float | None = None,
        height_m: float | None = None,
        radius_m: float | None = None,
    ) -> list[Organisation]:
        query = select(OrganisationORM).join(OrganisationORM.building)

        # Общий фильтр: координаты существуют, валидны и в пределах допустимых значений
        base_filter = (
            BuildingORM.coordinates.isnot(None),
            func.ST_IsValid(BuildingORM.coordinates),
            func.ST_X(BuildingORM.coordinates).between(-180, 180),
            func.ST_Y(BuildingORM.coordinates).between(-85, 85),
        )

        if radius_m:
            point = func.ST_SetSRID(func.ST_Point(center_lon, center_lat), 4326)
            query = query.where(
                *base_filter,
                func.ST_DWithin(
                    func.ST_Transform(func.ST_Force2D(BuildingORM.coordinates), 3857),
                    func.ST_Transform(func.ST_Force2D(point), 3857),
                    radius_m,
                ),
            )

        elif width_m and height_m:
            lat_delta = height_m / 111_000
            lon_delta = width_m / (111_000 * cos(radians(center_lat)))

            min_lat = center_lat - lat_delta / 2
            max_lat = center_lat + lat_delta / 2
            min_lon = center_lon - lon_delta / 2
            max_lon = center_lon + lon_delta / 2

            envelope = func.ST_MakeEnvelope(min_lon, min_lat, max_lon, max_lat, 4326)
            query = query.where(
                *base_filter,
                func.ST_Within(func.ST_Force2D(BuildingORM.coordinates), envelope),
            )

        query = query.options(
            joinedload(OrganisationORM.building),
            selectinload(OrganisationORM.activities),
        )

        result = await self.session.scalars(query)
        orgs = result.all()
        return [orm_to_domain(o) for o in orgs]

    async def commit(self):
        await self.session.commit()