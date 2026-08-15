from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_create_project():
    resp = client.post("/api/project", params={"name": "logo1", "width": 800, "height": 600})
    assert resp.status_code == 200
    data = resp.json()
    assert data["width"] == 800
    assert data["height"] == 600
    assert data["shapes"] == []


def test_save_and_load():
    resp = client.post("/api/project", params={"name": "mine"})
    assert resp.status_code == 200

    shapes = [{"type": "rect", "x": 10, "y": 20, "width": 100, "height": 50, "fill": "#ff0000"}]
    resp = client.put("/api/project/mine", json={"width": 500, "height": 500, "shapes": shapes})
    assert resp.status_code == 200

    resp = client.get("/api/project/mine")
    assert len(resp.json()["shapes"]) == 1


def test_export_svg():
    client.post("/api/project", params={"name": "svg1"})
    shapes = [
        {"type": "rect", "x": 0, "y": 0, "width": 100, "height": 100, "fill": "blue"},
        {"type": "circle", "x": 50, "y": 50, "r": 30, "fill": "red"},
        {"type": "text", "x": 10, "y": 80, "text": "Hello", "fill": "white"},
    ]
    client.put("/api/project/svg1", json={"width": 200, "height": 200, "shapes": shapes})

    resp = client.get("/api/project/svg1/export")
    assert resp.status_code == 200
    svg = resp.text
    assert "<svg" in svg
    assert "<rect" in svg
    assert "<circle" in svg
    assert "<text" in svg
    assert "Hello" in svg


def test_load_missing():
    resp = client.get("/api/project/nope")
    assert resp.status_code == 404
