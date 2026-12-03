import pytest
from app import create_app
from app import routes

@pytest.fixture()
def client():
    # Reset the in-memory data before each test.
    routes.inventory.clear()
    routes.next_id = 1
    app = create_app()
    app.config.update(TESTING=True)
    with app.test_client() as test_client:
        yield test_client

def test_health_endpoint(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.get_json()["message"] == "Inventory Management System API is running"

def test_create_and_list_inventory_item(client):
    response = client.post("/inventory", json={"name": "Keyboard", "quantity": 10})
    assert response.status_code == 201
    assert response.get_json()["name"] == "Keyboard"
    assert len(client.get("/inventory").get_json()) == 1

def test_get_inventory_item(client):
    created = client.post("/inventory", json={"name": "Mouse", "quantity": 5}).get_json()
    response = client.get(f"/inventory/{created['id']}")
    assert response.status_code == 200
    assert response.get_json()["name"] == "Mouse"

def test_update_inventory_quantity(client):
    created = client.post("/inventory", json={"name": "Monitor", "quantity": 2}).get_json()
    response = client.put(f"/inventory/{created['id']}", json={"quantity": 7})
    assert response.status_code == 200
    assert response.get_json()["quantity"] == 7

def test_delete_inventory_item(client):
    created = client.post("/inventory", json={"name": "Headset", "quantity": 3}).get_json()
    response = client.delete(f"/inventory/{created['id']}")
    assert response.status_code == 200
    assert client.get(f"/inventory/{created['id']}").status_code == 404

def test_reject_empty_item_name(client):
    response = client.post("/inventory", json={"name": "  ", "quantity": 1})
    assert response.status_code == 400

def test_reject_negative_quantity(client):
    response = client.post("/inventory", json={"name": "USB Cable", "quantity": -1})
    assert response.status_code == 400

def test_reject_non_integer_quantity(client):
    response = client.post("/inventory", json={"name": "USB Cable", "quantity": "five"})
    assert response.status_code == 400
