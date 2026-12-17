import requests

from config import API_BASE_URL


def delete_created_for_test(response, auth_headers):
    if response.status_code == 200:
        created_id = response.json()["message"].split(": ")[1]

        requests.delete(f"{API_BASE_URL}/v1/contacts/{created_id}", headers=auth_headers)