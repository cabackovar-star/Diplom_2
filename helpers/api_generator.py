import requests
import urls


class ApiClient:

    @staticmethod
    def register_user(payload):
        return requests.post(f"{urls.BASE_URL}{urls.USER_REGISTER}", json=payload)

    @staticmethod
    def login_user(payload):
        return requests.post(f"{urls.BASE_URL}{urls.USER_LOGIN}", json=payload)

    @staticmethod
    def delete_user(access_token):
        headers = {"Authorization": access_token}
        return requests.delete(f"{urls.BASE_URL}{urls.USER_DATA}", headers=headers)

    @staticmethod
    def update_user_data(payload, access_token=None):
        headers = {"Authorization": access_token} if access_token else {}
        return requests.patch(f"{urls.BASE_URL}{urls.USER_DATA}", json=payload, headers=headers)

    @staticmethod
    def create_order(payload, access_token=None):
        headers = {"Authorization": access_token} if access_token else {}
        return requests.post(f"{urls.BASE_URL}{urls.ORDERS}", json=payload, headers=headers)

    @staticmethod
    def get_user_orders(access_token=None):
        headers = {"Authorization": access_token} if access_token else {}
        return requests.get(f"{urls.BASE_URL}{urls.ORDERS}", headers=headers)

    @staticmethod
    def get_ingredients():
        return requests.get(f"{urls.BASE_URL}{urls.INGREDIENTS}")