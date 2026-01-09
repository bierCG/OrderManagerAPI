import pytest
from app.main import app
from app.database.connection import get_db
from sqlalchemy.orm import Session
from tests.database import engine_test, SessionTest
from fastapi.testclient import TestClient
from app.repositories.pedido_repository import PedidoRepository

@pytest.fixture
def db_session():
    connection = engine_test.connect()
    transaction = connection.begin()

    session: Session = SessionTest(bind=connection)

    try:
        yield session
    finally:
        session.close()
        if transaction.is_active: transaction.rollback()
        connection.close()

@pytest.fixture
def test_client(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    yield TestClient(app)

    app.dependency_overrides.clear()

@pytest.fixture
def pedido_repository(db_session):
    return PedidoRepository(db_session)