import requests

from tests.base import get_mediafile, reset_db  # noqa

DELETE_URL = "http://media:9006/internal/media/delete_mediafile/"


def check_response(response, status_code):
    assert response.status_code == status_code
    assert "message" in response.json()


def check_content_gone(id):
    get_response = get_mediafile(id)
    assert get_response.status_code == 200


def test_good():
    payload = {
        "id": 2,
    }
    response = requests.post(DELETE_URL, json=payload)
    assert response.status_code == 200
    assert response.text == ""
    check_content_gone(2)


def test_broken_source():
    payload = {
        "id": 4,
    }
    response = requests.post(DELETE_URL, json=payload)
    check_response(response, 404)


def test_empty():
    payload = {}
    response = requests.post(DELETE_URL, json=payload)
    check_response(response, 400)
