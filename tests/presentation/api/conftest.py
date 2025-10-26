import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from faker import Faker

from urban_catalog.presentation.api.app import create_app

faker = Faker()


@pytest.fixture(scope="function")
def db_session():
    engine = create_engine(
        "sqlite:///:memory:", connect_args={"check_same_thread": False}
    )
    Base.metadata.create_all(bind=engine)
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        # Удаляем таблицы после теста для очистки
        Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="function")
def client(db_session):
    """Создает TestClient с переопределенной зависимостью get_db."""

    def override_get_db():
        try:
            yield db_session
        finally:
            db_session.close()

    app = create_app()
    app.dependency_overrides[get_db] = override_get_db
    return TestClient(app)