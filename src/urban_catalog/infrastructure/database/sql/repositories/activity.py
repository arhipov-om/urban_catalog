from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from urban_catalog.domain.entities.activity import Activity
from urban_catalog.domain.repositories.activity import ActivityRepository
from urban_catalog.infrastructure.database.sql.models import ActivityORM


class SQLActivityRepository(ActivityRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_uid(self, uid: UUID) -> Activity | None:
        orm = await self.session.scalar(
            select(ActivityORM).where(ActivityORM.uid == uid)
        )
        if not orm:
            return None
        return Activity(uid=orm.uid, value=orm.value, parent_uid=orm.parent_uid)

    async def get_by_value(self, value: str) -> Activity | None:
        orm = await self.session.scalar(
            select(ActivityORM).where(ActivityORM.value.ilike(value))
        )
        if not orm:
            return None
        return Activity(uid=orm.uid, value=orm.value, parent_uid=orm.parent_uid)

    async def create(self, activity: Activity) -> Activity:
        orm = ActivityORM(
            uid=activity.uid, value=activity.value, parent_uid=activity.parent_uid
        )
        self.session.add(orm)
        return activity

    async def commit(self):
        await self.session.commit()
