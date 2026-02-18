from fastapi.testclient import TestClient

from src.main import app


def test_health():
    # Must use context manager to properly initialize lifespan events (model loading, Redis connection)
    with TestClient(app) as client:
        response = client.get("/lab/health")
        assert response.status_code == 200


def test_predict_basic():
    with TestClient(app) as lifespanned_client:
        data = {
            "MedInc": 1,
            "HouseAge": 1,
            "AveRooms": 3,
            "AveBedrms": 3,
            "Population": 3,
            "AveOccup": 5,
            "Latitude": 1,
            "Longitude": 1,
        }
        response = lifespanned_client.post(
            "/lab/predict",
            json=data,
        )
        assert response.status_code == 200
        assert isinstance(response.json()["prediction"], float)


def test_bulk_predict_basic():
    with TestClient(app) as lifespanned_client:
        data = {
            "houses": [
                {
                    "MedInc": 1,
                    "HouseAge": 1,
                    "AveRooms": 3,
                    "AveBedrms": 3,
                    "Population": 3,
                    "AveOccup": 5,
                    "Latitude": 1,
                    "Longitude": 1,
                },
                {
                    "MedInc": 0,
                    "HouseAge": 1,
                    "AveRooms": 3,
                    "AveBedrms": 3,
                    "Population": 3,
                    "AveOccup": 5,
                    "Latitude": 1,
                    "Longitude": 1,
                },
            ]
        }
        response = lifespanned_client.post(
            "/lab/bulk-predict",
            json=data,
        )
        assert response.status_code == 200
        assert isinstance(response.json()["predictions"], list)
        assert isinstance(response.json()["predictions"][0], float)
        assert isinstance(response.json()["predictions"][1], float)
