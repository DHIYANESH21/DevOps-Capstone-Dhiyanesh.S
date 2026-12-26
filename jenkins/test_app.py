import pytest
from app import app

def test_home_route(tmp_path, monkeypatch):
    monkeypatch.setenv("DATA_DIR", str(tmp_path))

    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert response.json["message"] == "Hello from Jenkins Pipeline!"
    assert response.json["data_dir"] == str(tmp_path)O

