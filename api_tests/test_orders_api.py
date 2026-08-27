from helpers.api_generator import ApiClient


class TestOrdersApi:

    def test_create_order_authorized_success(self, created_user):
        _, access_token = created_user
        ingredients_resp = ApiClient.get_ingredients()
        ingredient_ids = [item["_id"] for item in ingredients_resp.json().get("data", [])[:2]]

        payload = {"ingredients": ingredient_ids}
        response = ApiClient.create_order(payload, access_token=access_token)

        assert response.status_code == 200
        assert response.json().get("success") is True
        assert "order" in response.json()

    def test_create_order_unauthorized_success(self):
        ingredients_resp = ApiClient.get_ingredients()
        ingredient_ids = [item["_id"] for item in ingredients_resp.json().get("data", [])[:2]]

        payload = {"ingredients": ingredient_ids}
        response = ApiClient.create_order(payload, access_token=None)

        assert response.status_code == 200
        assert response.json().get("success") is True

    def test_create_order_without_ingredients_error(self, created_user):
        _, access_token = created_user
        payload = {"ingredients": []}

        response = ApiClient.create_order(payload, access_token=access_token)

        assert response.status_code == 400
        assert response.json().get("message") == "Ingredient ids must be provided"

    def test_create_order_invalid_ingredient_hash_error(self, created_user):
        _, access_token = created_user
        payload = {"ingredients": ["invalid_hash_123", "invalid_hash_456"]}

        response = ApiClient.create_order(payload, access_token=access_token)

        assert response.status_code == 500

    def test_get_user_orders_authorized_success(self, created_user):
        _, access_token = created_user
        response = ApiClient.get_user_orders(access_token=access_token)

        assert response.status_code == 200
        assert response.json().get("success") is True
        assert "orders" in response.json()

    def test_get_user_orders_unauthorized_error(self):
        response = ApiClient.get_user_orders(access_token=None)

        assert response.status_code == 401
        assert response.json().get("message") == "You should be authorised"