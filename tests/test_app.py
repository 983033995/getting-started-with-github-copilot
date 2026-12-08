import sys
from pathlib import Path

from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from app import app

client = TestClient(app)


def test_list_activities():
    # Arrange
    # Act
    response = client.get("/activities")
    # Assert
    assert response.status_code == 200
    data = response.json()
    assert "Chess Club" in data
    assert "Drama Club" in data
    assert len(data) >= 4


def test_successful_signup():
    # Arrange
    email = "newstudent@mergington.edu"
    # Act
    response = client.post(
        "/activities/Art%20Club/signup",
        params={"email": email},
    )
    # Assert
    assert response.status_code == 200
    assert "Signed up" in response.json()["message"]


def test_duplicate_signup():
    # Arrange
    email = "michael@mergington.edu"
    # Act
    response = client.post(
        "/activities/Chess%20Club/signup",
        params={"email": email},
    )
    # Assert
    assert response.status_code == 400
    assert "already" in response.json()["detail"].lower()






































