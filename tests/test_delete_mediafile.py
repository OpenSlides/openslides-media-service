import requests

from tests.base import get_mediafile, reset_db  # noqa

DELETE_URL = "http://media:9006/internal/media/delete_mediafile/"

def get_recreate_payload(id_):
    response = get_mediafile(id_)
    assert response.status_code == 200, "Setup failed"
    assert isinstance(unclean_mimetype:=response.headers.get("Content-Type"), str)
    return {"id": id_, "file": response.content.decode(), "mimetype": unclean_mimetype.split(";")[0]}

def recreate(data):
    resp = requests.post("http://media:9006/internal/media/upload_mediafile/", json=data)
    assert resp.status_code == 200, f"Cleanup failed while trying to recreate {data}: {resp.text}"

def check_response(response, status_code):
    assert response.status_code == status_code
    assert "message" in response.json()


def check_content_gone(id):
    get_response = get_mediafile(id)
    assert get_response.status_code == 200, get_response.text
    assert not get_response.content


def test_good():
    id = 2
    data = get_recreate_payload(id)
    payload = {
        "id": id,
    }
    response = requests.post(DELETE_URL, json=payload)
    assert response.status_code == 200, response.text
    assert response.text == ""
    check_content_gone(id)
    # recreate(data)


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
