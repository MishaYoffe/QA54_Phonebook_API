from dataclasses import asdict

import pytest
import requests

from config import API_BASE_URL
from example import payload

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


@pytest.mark.parametrize(
    "field,bad_value",

    [

        pytest.param("username", "testgmail.com", id="username"),
        pytest.param("password", "asdfghjqwe", id="password1"),
        pytest.param("password", "Password1234", id="password2"),
        pytest.param("password", "test$", id="password3")

    ]

)

def test_registration_invalid_value(new_user, field, bad_value):
    payload = asdict(new_user)
    payload[field] = bad_value

    response = requests.post(f"{API_BASE_URL}/v1/user/registration/usernamepassword", json=payload)
    assert response.status_code == 400
    assert field in response.json()["message"]


@pytest.mark.parametrize("absent_field", ["username", "password"])
def test_registration_with_absent_field(new_user, absent_field):
    payload = asdict(new_user)

    del payload[absent_field]

    response = requests.post(f"{API_BASE_URL}/v1/user/registration/usernamepassword", json=payload)

    assert response.status_code == 400

    assert absent_field in response.json()["message"]



@pytest.mark.parametrize("empty_field", ["username", "password"])
def test_registration_with_empty_field(new_user, empty_field):
    payload = asdict(new_user)
    payload[empty_field] = ""

    response = requests.post(f"{API_BASE_URL}/v1/user/registration/usernamepassword", json=payload)

    assert response.status_code == 400
    if empty_field == "username":
        assert empty_field in response.json()["message"]





def test_registration_with_duplicate_user(new_user):
    payload = asdict(new_user)

    first_response = requests.post(f"{API_BASE_URL}/v1/user/registration/usernamepassword", json=payload)

    assert first_response.status_code == 200

    second_response = requests.post(f"{API_BASE_URL}/v1/user/registration/usernamepassword", json=payload)

    assert second_response.status_code == 409

    assert "User already exists" in second_response.json()["message"]

    assert second_response.json()["status"] == 409

    assert second_response.json()["error"] == "Conflict"

    assert second_response.json()["path"] == "/v1/user/registration/usernamepassword"











