import allure
import pytest
from api.requests import create_user, login_user, delete_user
from helpers.helpers import Person
from data.status_code import StatusCode
from data.messages import TextResponse


class TestCreateLogin:

    @allure.title('Проверка входа под существующим пользователем')
    def test_login_with_existing_user_success(self):
        """
        Тест проверяет успешный вход под существующим пользователем.
        """
        # Создаем пользователя напрямую
        payload = Person.create_data_correct_user()
        create_response = create_user(payload)

        # Пропускаем если пользователь не создан
        if create_response.status_code != StatusCode.OK:
            pytest.skip("Не удалось создать пользователя для теста")

        with allure.step("Подготовить данные для логина"):
            login_payload = {
                "email": payload["email"],
                "password": payload["password"]
            }

        with allure.step("Вызвать метод login_user"):
            login_response = login_user(login_payload)

        with allure.step("Проверить успешный вход"):
            assert login_response.status_code == StatusCode.OK
            assert login_response.json().get("success") == True
            assert "accessToken" in login_response.json()
            assert "refreshToken" in login_response.json()
            assert login_response.json().get("user") is not None
            assert login_response.json()["user"]["email"] == payload["email"]
            assert login_response.json()["user"]["name"] == payload["name"]

        # Очистка
        if create_response.status_code == StatusCode.OK:
            token = create_response.json()["accessToken"]
            delete_user(token)

    @allure.title('Проверка входа с неверным логином и паролем')
    def test_login_with_invalid_credentials_should_fail(self):
        """
        Тест проверяет ошибку при входе с неверными учетными данными.
        """
        invalid_payload = {
            "email": "nonexistent@example.com",
            "password": "wrongpassword123"
        }

        response = login_user(invalid_payload)

        assert response.status_code == StatusCode.UNAUTHORIZED
        assert response.json().get("success") == False
        assert response.json().get("message") == TextResponse.INVALID_CREDENTIALS