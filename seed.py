import asyncio
import random

from environs import env
from faker import Faker

from urban_catalog.application.services.activity import ActivityService
from urban_catalog.application.services.organisation import OrganisationService
from urban_catalog.infrastructure.config import get_config
from urban_catalog.infrastructure.database.sql.core import (
    get_engine,
    get_session,
    get_sessionmaker,
)
from urban_catalog.infrastructure.database.sql.repositories.activity import (
    SQLActivityRepository,
)
from urban_catalog.infrastructure.database.sql.repositories.organisation import (
    SQLOrganisationRepository,
)

faker = Faker()


async def seed_organisations(service: OrganisationService, count: int = 50):
    for _ in range(count):
        new_organisation = {
            "name": faker.company(),
            "telephone_numbers": [faker.phone_number() for _ in range(2)],
            "building": {
                "address": faker.address(),
                "coordinates": {
                    "latitude": float(faker.latitude()),
                    "longitude": float(faker.longitude()),
                },
            },
            "activities": [
                {"value": faker.bs(), "parent_value": random.choice([faker.bs(), None])}
                for _ in range(2)
            ],
        }
        await service.create_new_organisation(new_organisation)


async def start():
    env.read_env()
    config = get_config(env)
    async for session in get_session(
        sessionmaker=get_sessionmaker(get_engine(config=config))
    ):

        await seed_organisations(
            service=OrganisationService(
                organisation_repository=SQLOrganisationRepository(session),
                activity_service=ActivityService(
                    activity_repository=SQLActivityRepository(session)
                ),
            )
        )


if __name__ == "__main__":

    asyncio.run(start())