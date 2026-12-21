import pytest

from app import create_app


@pytest.fixture
def client():
    return create_app().test_client()


def test_health(client):
    assert client.get("/health").get_json() == {"status": "ok"}


def test_admin_requires_token(client):
    assert client.get("/admin/ping").status_code == 403
