import requests
from config.settings import BASE_URL, REQRES_API_KEY


class ApiClient:
    def __init__(self):
        self.base_url = BASE_URL
        self.headers = {
            "x-api-key": REQRES_API_KEY,
            "User-Agent": "pytest-api-framework/1.0"
        }

    def get_user(self, user_id):
        url = f"{self.base_url}/users/{user_id}"
        response = requests.get(url, headers=self.headers)
        return response