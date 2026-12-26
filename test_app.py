
import pytest
from app import app

@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("DATA_DIR", str(tmp_path))
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client, tmp_path

def test_home_route(client):
    flask_client, tmp_path = client

    response = flask_client.get("/")

    assert response.status_code == 200
    assert response.json["message"] == "NEW GREETING : Hello from Jenkins Pipeline! again"
    assert response.json["data_dir"] == str(tmp_path)
