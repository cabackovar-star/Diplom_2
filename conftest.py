import pytest
from helpers.api_generator import ApiClient
from helpers.data_generator import generate_user_data


@pytest.fixture
def created_user():
    user_payload = generate_user_data()
    response = ApiClient.register_user(user_payload)
    access_token = response.json().get("accessToken")

    yield user_payload, access_token

    if access_token:
        ApiClient.delete_user(access_token)