from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database import Base
from app import models
from app.main import app, get_db

# Create a separate test database
TEST_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(TEST_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


from app.main import get_db
app.dependency_overrides[get_db] = override_get_db

Base.metadata.create_all(bind=engine)
client = TestClient(app)


def test_create_expense():
    response = client.post("/expenses/", json={
        "amount": 25.50,
        "description": "Lunch",
        "category": "Food",
        "date": "2024-06-15T12:00:00"
    })

    assert response.status_code == 200
    data = response.json()
    assert data["amount"] == 25.5
    assert data["description"] == "Lunch"
    assert data["category"] == "Food"
    assert "id" in data

def test_read_expenses():
    response = client.get("/expenses/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0

def test_read_expense_not_found():
    response = client.get("/expenses/999")
    assert response.status_code == 404
    data = response.json()
    assert data["detail"] == "Expense not found"


def test_delete_expense():
    # First, create an expense with POST request
    response = client.post("/expenses/", json={
        "amount": 10.00,
        "description": "Coffee",
        "category": "Beverage",
        "date": "2024-06-15T08:00:00"
    })
    expense_id = response.json()["id"]
    # Now, delete the expense
    delete_response = client.delete(f"/expenses/{expense_id}")
    assert delete_response.status_code == 200
    delete_data = delete_response.json()
    assert delete_data["detail"] == "Expense deleted"

    