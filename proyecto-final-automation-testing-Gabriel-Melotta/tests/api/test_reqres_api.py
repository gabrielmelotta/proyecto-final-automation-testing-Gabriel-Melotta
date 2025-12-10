import requests

BASE_API = "https://reqres.in/api"


def test_get_single_user_success():
    resp = requests.get(f"{BASE_API}/users/2")
    assert resp.status_code == 200
    data = resp.json()
    assert "data" in data
    assert data["data"]["id"] == 2


def test_post_create_user():
    payload = {"name": "Marisa", "job": "QA Automation"}
    resp = requests.post(f"{BASE_API}/users", json=payload)

    assert resp.status_code == 201
    data = resp.json()
    assert data["name"] == "Marisa"
    assert "id" in data
    assert "createdAt" in data


def test_delete_user():
    resp = requests.delete(f"{BASE_API}/users/2")
    assert resp.status_code == 204
    assert resp.text == ""
