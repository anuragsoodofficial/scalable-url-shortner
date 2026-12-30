import os

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, make_url
from sqlalchemy.orm import Session

from app.database import get_db
from app.main import app


@pytest.fixture(scope="session")
def test_engine():

    url = os.environ["TEST_DATABASE_URL"]

    if make_url(url).database != "url_shortener_test":
        raise RuntimeError("Unsafe test database")

    engine = create_engine(url)

    try:
        yield engine
    finally:
        engine.dispose()


@pytest.fixture
def db_session(test_engine):

    with test_engine.connect() as connection:

        transaction = connection.begin()

        try:
            with Session(
                bind=connection,
                join_transaction_mode="create_savepoint",
            ) as session:

                yield session

        finally:
            transaction.rollback()


@pytest.fixture
def client(db_session, monkeypatch):

    def override_get_db():
        yield db_session

    monkeypatch.setitem(
        app.dependency_overrides,
        get_db,
        override_get_db,
    )

    with TestClient(app) as test_client:
        yield test_client