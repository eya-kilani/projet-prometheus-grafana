from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_list_items():
    response = client.get("/items")
    assert response.status_code == 200
    assert "1" in response.json()


def test_get_item_found():
    response = client.get("/items/1")
    assert response.status_code == 200
    assert response.json()["name"] == "Clavier mécanique"


def test_get_item_not_found():
    response = client.get("/items/999")
    assert response.status_code == 404


def test_create_item():
    new_item = {"name": "Casque audio", "price": 79.99, "in_stock": True}
    response = client.post("/items/4", json=new_item)
    assert response.status_code == 201
    assert response.json()["id"] == 4


def test_slow_endpoint():
    response = client.get("/slow")
    assert response.status_code == 200
    assert "delay_seconds" in response.json()


def test_error_endpoint():
    response = client.get("/error")
    assert response.status_code == 500
