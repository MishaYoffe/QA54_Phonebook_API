from dataclasses import asdict

import pytest
import requests

from config import API_BASE_URL
from example import response


def test_get_contacts_withaut_token():
    responce = requests.get(f"{API_BASE_URL}/v1/contacts")
    assert responce.status_code == 403

def test_get_contacts_with_token_success(auth_headers):
    response = requests.get(f"{API_BASE_URL}/v1/contacts", headers=auth_headers)
    assert response.status_code == 200

    body = response.json()
    assert "contacts" in body
    assert isinstance(body["contacts"], list)


@pytest.mark.parametrize(
    "auth_token",[
        pytest.param("Bearer 12345ertryrt", id="Bearer token"),
        pytest.param("Bearer", id="Bearer token empty"),
        pytest.param("Basic 12345ertryrt", id="Bearer token wrong")

     ]

)

def test_get_contacts_with_format_token(auth_token):

    response = requests.get(f"{API_BASE_URL}/v1/contacts", headers={"Authorization": auth_token})

    assert response.status_code == 401

    assert "message" in response.json()





def test_add_contact(auth_headers, contact_data):
    new_contact = asdict(contact_data)

    response = requests.post(f"{API_BASE_URL}/v1/contacts", json=new_contact, headers=auth_headers)
    assert response.status_code == 200
    body = response.json()
    assert "Contact" in response.json()['message']


    list_contacts = requests.get(f"{API_BASE_URL}/v1/contacts", headers=auth_headers)
    contactsList = list_contacts.json()["contacts"]
    contactsMatching = [
        contact
        for contact in contactsList
        if contact["name"] == new_contact["name"]
           and contact["lastName"] == new_contact["lastName"]
           and contact["email"] == new_contact["email"]
           and contact["phone"] == new_contact["phone"]
           and contact["address"] == new_contact["address"]
           and contact["description"] == new_contact["description"]
    ]

    assert len(contactsMatching)>0


@pytest.mark.parametrize(
    "req_fields",[
        "name", "lastName", "address",
    ]
)

def test_add_contact_with_req_fields(auth_headers, contact_data, req_fields):

    payload = asdict(contact_data)

    del payload[req_fields]

    response = requests.post(f"{API_BASE_URL}/v1/contacts", json=payload, headers=auth_headers)

    assert response.status_code == 400
    assert req_fields in response.json()["message"]

