import pytest
from helpers.api_generator import ApiClient
from helpers.data_generator import generate_user_data


class TestUserApi:

    def test_create_unique_user_success(self):
        payload = generate_user_data()
        response = ApiClient.register_user(payload)

        assert response.status_code == 200
        assert response.json().get("success") is True

        access_token = response.json().get("accessToken")
        ApiClient.delete_user(access_token)

    def test_create_existing_user_error(self):
        payload = generate_user_data()
        register_response = ApiClient.register_user(payload)
        access_token = register_response.json().get("accessToken")

        response = ApiClient.register_user(payload)

        assert response.status_code == 403
        assert response.json().get("message") == "User already exists"

        ApiClient.delete_user(access_token)

    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_missing_required_field_error(self, missing_field):
        payload = generate_user_data()
        del payload[missing_field]

        response = ApiClient.register_user(payload)

        assert response.status_code == 403
        assert response.json().get("message") == "Email, password and name are required fields"

    def test_login_success(self):
        payload = generate_user_data()
        register_response = ApiClient.register_user(payload)
        access_token = register_response.json().get("accessToken")

        login_payload = {"email": payload["email"], "password": payload["password"]}
        response = ApiClient.login_user(login_payload)

        assert response.status_code == 200
        assert response.json().get("success") is True

        ApiClient.delete_user(access_token)

    def test_login_wrong_credentials_error(self):
        payload = {"email": "invalid_user_12345@test.ru", "password": "wrong_password"}
        response = ApiClient.login_user(payload)

        assert response.status_code == 401
        assert response.json().get("message") == "email or password are incorrect"

    def test_update_user_data_authorized_success(self, created_user):
        _, access_token = created_user
        new_data = {"name": "UpdatedName"}

        response = ApiClient.update_user_data(new_data, access_token=access_token)

        assert response.status_code == 200
        assert response.json().get("success") is True
        assert response.json().get("user").get("name") == "UpdatedName"

    def test_update_user_data_unauthorized_error(self):
        new_data = {"name": "UpdatedName"}
        response = ApiClient.update_user_data(new_data, access_token=None)

        assert response.status_code == 401
        assert response.json().get("message") == "You should be authorised"