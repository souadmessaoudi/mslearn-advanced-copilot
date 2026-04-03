from main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_countries():
    response = client.get("/countries")
    assert response.status_code == 200
    assert sorted(response.json()) == ["England", "France", "Germany", "Italy", "Peru", "Portugal", "Spain"]
    

def test_cities():
    response = client.get("/countries/England")
    assert response.status_code == 200
    assert sorted(response.json()) == ["Birmingham", "London", "Manchester"]

def test_cities_spain():
    """
    Test the /countries/{country} endpoint with Spain as the country.
    
    Verifies that the endpoint returns a 200 status code and the correct
    list of cities available for Spain.
    """
    response = client.get("/countries/Spain")
    assert response.status_code == 200
    assert response.json() == ["Seville"]