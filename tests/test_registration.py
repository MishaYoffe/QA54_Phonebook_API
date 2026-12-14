from dataclasses import asdict

import requests

from config import API_BASE_URL

from models.user import User


def test_registration_success(new_user):
    payload = asdict(new_user)
    response = requests.post(f"{API_BASE_URL}/v1/user/registration/usernamepassword", json=payload)
    assert response.status_code == 200
    body = response.json()
    assert "token" in body
    assert len(body["token"]) > 0



def test_registration_invalid_email():
    user = User(

        username="",

        password="Aa123456!"

    )

    payload = asdict(user)
    response = requests.post(f"{API_BASE_URL}/v1/user/registration/usernamepassword", json=payload)
    assert response.status_code == 400
    body = response.json()
    assert "username" in body ["message"]
    assert body["status"] == 400
    assert body["error"] == "Bad Request"


def test_registration_invalid_password(unique_email):

    payload = {

        "username": unique_email,

        "password": "aa123456!"

    }

    response = requests.post(f"{API_BASE_URL}/v1/user/registration/usernamepassword", json=payload)
    assert response.status_code == 400
    body = response.json()
    assert "password" in body["message"]
    assert body["status"] == 400
    assert body["error"] == "Bad Request"




