import requests
import allure
from src.constants import (API_URL, REGISTER_ENDPOINT, USER_ENDPOINT)


class StellarBurgerApiClient:
    @allure.step("Зарегистрировать пользователя через API")
    def register_user(self, user_data):
        return requests.post(f"{API_URL}{REGISTER_ENDPOINT}", json=user_data).json()

    @allure.step("Удалить пользователя через API")
    def delete_user(self, access_token):
        requests.delete(f"{API_URL}{USER_ENDPOINT}", headers={
                "Authorization": f"Bearer {access_token}"
            }
        )
    