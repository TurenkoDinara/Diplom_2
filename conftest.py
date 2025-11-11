import pytest
import allure
import requests
from helpers.helpers import Person
from api.endpoints import Endpoints
from data.status_code import StatusCode


@pytest.fixture
def create_new_user():
    """
    Фикстура для создания тестового пользователя.
    """
    with allure.step("Создать тестового пользователя"):
        payload = Person.create_data_correct_user()
        with allure.step("Отправить POST запрос для создания пользователя"):
            response = requests.post(Endpoints.REGISTER_USER_URL, json=payload)

    yield payload, response

    with allure.step("Удалить тестового пользователя"):
        if response.status_code == StatusCode.OK and response.json().get("success"):
            token = response.json()["accessToken"]
            with allure.step("Отправить DELETE запрос для удаления пользователя"):
                requests.delete(
                    Endpoints.DELETE_USER_URL,
                    headers={"Authorization": f"Bearer {token}"}
                )