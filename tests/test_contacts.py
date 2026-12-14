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


def test_add_contact(auth_headers):
    new_contact = {
        "name": "Kristina",
        "lastName": "Tomash",
        "email": "test123@gmail.com",
        "phone": "0534343434",
        "address": "Tel Aviv",
        "description": "test contact"
    }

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


