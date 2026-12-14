from dataclasses import asdict

import requests

from config import TEST_USER_EMAIL, TEST_USER_PASSWORD, API_BASE_URL

from models.user import User


def test_login_with_valid_data():
    user = User(

        username = TEST_USER_EMAIL,
        password = TEST_USER_PASSWORD
    )

    payload = asdict(user)

    response = requests.post(
        f"{API_BASE_URL}/v1/user/login/usernamepassword",
        json=payload
    )

    assert response.status_code == 200

    body = response.json()
    assert "token" in body
    assert len(body["token"]) > 0
    assert "application/json" in response.headers["Content-Type"]


