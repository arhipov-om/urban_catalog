from urban_catalog.domain.entities.activity import Activity
from urban_catalog.domain.repositories.activity import ActivityRepository


class ActivityError(Exception):
    pass


class ActivityService:
    def __init__(self, activity_repository: ActivityRepository):
        self.repository = activity_repository

    async def create_activity(
        self, value: str, parent_value: str | None = None
    ) -> Activity:
        parent = None
        if parent_value:
            parent = await self.repository.get_by_value(parent_value)
            if not parent:
                raise ActivityError("Parent activity not found")

        if parent and parent.get_depth() >= Activity.MAX_DEPTH:
            raise ActivityError(
                f"Нельзя добавлять более {Activity.MAX_DEPTH} уровней вложенности"
            )

        new_activity = Activity.create(
            value=value, parent_uid=parent.uid if parent else None
        )

        if parent:
            parent.add_child(new_activity)

        await self.repository.create(new_activity)
        await self.repository.commit()

        return new_activity
