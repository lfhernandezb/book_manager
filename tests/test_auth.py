from fastapi.testclient import TestClient

from app.config import settings

def test_register_user(client: TestClient):
    register_user = settings.tests.register_user
    response = client.post(
        "/auth/register",
        json=register_user.model_dump()
    )
    assert response.status_code == 200
    assert response.json()["username"] == register_user.username
    assert response.json()["role"] == register_user.role

def test_login_user(client: TestClient):
    login_user = settings.tests.login_user
    # Register first
    client.post(
        "/auth/register",
        json=login_user.model_dump()
    )
    # Login
    response = client.post(
        "/auth/login",
        data={"username": login_user.username, "password": login_user.password}
    )
    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"

def test_login_invalid(client: TestClient):
    invalid_login = settings.tests.invalid_login
    response = client.post(
        "/auth/login",
        data={"username": invalid_login.username, "password": invalid_login.password}
    )
    assert response.status_code == 401
