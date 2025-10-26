from urban_catalog.application.services.activity import ActivityService
from urban_catalog.domain.entities.building import Building
from urban_catalog.domain.entities.organisation import Organisation
from urban_catalog.domain.repositories.organisation import OrganisationRepository

# TODO: В идеале использовать DTO.


class OrganisationService:
    def __init__(self,
                 organisation_repository: OrganisationRepository,
                 activity_service: ActivityService,
                 ):
        self.organisation_repository = organisation_repository
        self.activity_service = activity_service

    async def create_new_organisation(self, new_organisation: dict) -> dict:
        # Создаем активности через ActivityService
        activities = []
        for activity_payload in new_organisation["activities"]:
            activity = await self.activity_service.create_activity(
                value=activity_payload["value"],
                parent_value=activity_payload.get("parent_value")
            )
            activities.append(activity)

        # Создаем здание
        building = Building.create(**new_organisation["building"])

        # Создаем организацию
        org = Organisation.create(
            name=new_organisation["name"],
            telephone_numbers=new_organisation["telephone_numbers"],
            building=building,
            activities=activities,
        )

        org = await self.organisation_repository.create(new_organisation=org)
        await self.organisation_repository.commit()

        return org.to_dict()
