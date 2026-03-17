from fastapi.testclient import TestClient

from app.config import settings

def get_auth_header(client: TestClient, username, password):
    response = client.post(
        "/auth/login",
        data={"username": username, "password": password}
    )
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

def test_books_rbac(client: TestClient):
    admin_user = settings.tests.admin_user
    normal_user = settings.tests.normal_user
    book = settings.tests.book

    # Register Admin and User
    client.post("/auth/register", json=admin_user.model_dump())
    client.post("/auth/register", json=normal_user.model_dump())
    
    admin_header = get_auth_header(client, admin_user.username, admin_user.password)
    user_header = get_auth_header(client, normal_user.username, normal_user.password)
    
    # 1. Admin creates book (Authorized)
    response = client.post("/books/", json=book.model_dump(), headers=admin_header)
    assert response.status_code == 201
    book_id = response.json()["id"]
    
    # 2. User tries to create book (Forbidden)
    response = client.post("/books/", json=book.model_dump(), headers=user_header)
    assert response.status_code == 403
    
    # 3. User reads books (Authorized)
    response = client.get("/books/", headers=user_header)
    assert response.status_code == 200
    assert len(response.json()) >= 1
    
    # 4. User tries to delete book (Forbidden)
    response = client.delete(f"/books/{book_id}", headers=user_header)
    assert response.status_code == 403
    
    # 5. Admin deletes book (Authorized)
    response = client.delete(f"/books/{book_id}", headers=admin_header)
    assert response.status_code == 200
    assert response.json()["message"] == "Book deleted successfully"

def test_anonymous_access(client: TestClient):
    response = client.get("/books/")
    assert response.status_code == 401
