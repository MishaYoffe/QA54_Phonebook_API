import uuid
from dataclasses import asdict

import pytest

from config import TEST_USER_EMAIL, TEST_USER_PASSWORD, API_BASE_URL

import requests

from models.user import User

from faker import Faker

from models.contact import Contact

faker = Faker()



@pytest.fixture

def auth_token():

    payload = {

        "username": TEST_USER_EMAIL,

        "password": TEST_USER_PASSWORD

    }

    response = requests.post(

        f"{API_BASE_URL}/v1/user/login/usernamepassword",

        json=payload

    )

    assert response.status_code == 200

    token = response.json()["token"]

    return token

@pytest.fixture
def auth_headers(auth_token):
    return{"Authorization": f"Bearer {auth_token}"}


@pytest.fixture

def unique_email():

    return f"test_{uuid.uuid4().hex[:6]}@gmail.com"

@pytest.fixture
def new_user(unique_email):
    return User(
        username=unique_email,
        password="Aa123456!"
    )

@pytest.fixture
def new_user(unique_email):
    return User(
        username=unique_email,
        password="Aa123456!"
    )


@pytest.fixture

def contact_data():

    return Contact(

        faker.first_name(),

        faker.last_name(),

        faker.email(),

        faker.numerify("055#######"),

        faker.street_address(),

        faker.sentence(nb_words=4)

    )


@pytest.fixture
def created_contact(auth_headers,contact_data):
    payload = asdict(contact_data)
    response = requests.post(f"{API_BASE_URL}/v1/contacts", json=payload, headers=auth_headers)
    assert response.status_code == 200

    payload["id"] = response.json()["message"].split(": ")[1]
    return payload