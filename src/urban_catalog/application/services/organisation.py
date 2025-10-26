from uuid import UUID

from urban_catalog.application.services.activity import ActivityService
from urban_catalog.domain.entities.building import Building
from urban_catalog.domain.entities.organisation import Organisation
from urban_catalog.domain.repositories.organisation import OrganisationRepository

# TODO: В идеале использовать DTO.


class OrganisationService:
    def __init__(
        self,
        organisation_repository: OrganisationRepository,
        activity_service: ActivityService,
    ):
        self.organisation_repository = organisation_repository
        self.activity_service = activity_service

    async def create_new_organisation(self, new_organisation: dict) -> dict:
        activities = []
        for activity_payload in new_organisation["activities"]:
            activity = await self.activity_service.create_activity(
                value=activity_payload["value"],
                parent_value=activity_payload.get("parent_value"),
            )
            activities.append(activity)

        building = Building.create(**new_organisation["building"])

        org = Organisation.create(
            name=new_organisation["name"],
            telephone_numbers=new_organisation["telephone_numbers"],
            building=building,
            activities=activities,
        )

        org = await self.organisation_repository.create(new_organisation=org)

        return org.to_dict()

    async def get_organisations(
        self,
        uuid: UUID | None = None,
        name: str | None = None,
        activity_value: str | None = None,
        building_uid: UUID | None = None,
    ) -> list[Organisation]:
        return await self.organisation_repository.get_organisations(
            uuid=uuid,
            name=name,
            activity_value=activity_value,
            building_uid=building_uid,
        )

    async def get_organisations_by_geo(
        self,
        center_lat: float,
        center_lon: float,
        width_m: float | None,
        height_m: float | None,
        radius_m: float | None,
    ) -> list[Organisation]:
        return await self.organisation_repository.get_organisations_by_geo(
            center_lat=center_lat,
            center_lon=center_lon,
            width_m=width_m,
            height_m=height_m,
            radius_m=radius_m,
        )