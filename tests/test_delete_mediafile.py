import base64

import requests

from tests.base import get_mediafile, reset_db  # noqa

DELETE_URL = "http://media:9006/internal/media/delete_mediafile/"
UPLOAD_URL = "http://media:9006/internal/media/upload_mediafile/"


def check_response(response, status_code):
    assert callable(getattr(response, "json")), response
    assert "message" in response.json(), response
    assert response.status_code == status_code, response.json()["message"]


def check_content_gone(id_):
    get_response = get_mediafile(id_)
    assert get_response.status_code == 404, get_response.text
    assert (
        f"Media-Server: The mediafile with id {id_} could not be found."
        == get_response.json()["message"]
    )


def test_good():
    payload = {
        "file": base64.b64encode(b"testtesttest").decode(),
        "id": 1,
        "mimetype": "text/plain",
    }
    resp = requests.post(UPLOAD_URL, json=payload)
    assert resp.status_code == 200, resp.text
    id_ = 1
    payload = {"id": id_}
    response = requests.post(DELETE_URL, json=payload)
    assert response.status_code == 200, response.text
    assert response.text == ""
    check_content_gone(id_)


def test_broken_source():
    payload = {
        "id": 4,
    }
    response = requests.post(DELETE_URL, json=payload)
    check_response(response, 500)
    assert (
        response.json()["message"]
        == "Media-Server: Couldn't delete file with id 4: Not found."
    )


def test_empty():
    payload = {}
    response = requests.post(DELETE_URL, json=payload)
    check_response(response, 400)
    assert response.json()["message"] == "Media-Server: Cannot delete without id."
