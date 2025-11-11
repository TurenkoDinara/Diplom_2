import allure
import pytest
from api.requests import create_user, delete_user
from helpers.helpers import Person
from data.status_code import StatusCode
from data.messages import TextResponse


class TestCreateUser:

    @allure.title('Создание уникального пользователя')
    def test_create_unique_user_success(self, create_new_user):
        """
        Тест проверяет успешное создание уникального пользователя.
        Фикстура create_new_user используется только для очистки в конце.
        """
        # Создаем пользователя напрямую, не используя фикстуру для создания
        payload = Person.create_data_correct_user()
        response = create_user(payload)

        with allure.step("Проверить успешное создание пользователя"):
            assert response.status_code == StatusCode.OK
            assert response.json().get("success") == True
            assert response.json().get("accessToken") is not None
            assert response.json().get("refreshToken") is not None
            assert response.json().get("user") is not None
            assert response.json()["user"]["email"] == payload["email"]
            assert response.json()["user"]["name"] == payload["name"]

        with allure.step("Очистка через фикстуру"):
            # Фикстура create_new_user автоматически удалит пользователя в своем teardown
            # Но нам нужно убедиться, что наш пользователь тоже удаляется
            if response.status_code == StatusCode.OK:
                token = response.json()["accessToken"]
                delete_user(token)

    @allure.title('Создание пользователя, который уже зарегистрирован')
    def test_create_existing_user_should_fail(self, create_new_user):
        """
        Тест проверяет ошибку при создании уже зарегистрированного пользователя.
        """
        # Создаем первого пользователя
        payload = Person.create_data_correct_user()
        first_response = create_user(payload)

        # Если первый пользователь не создался, пропускаем тест
        if first_response.status_code != StatusCode.OK:
            pytest.skip("Не удалось создать первого пользователя для теста")

        with allure.step("Попытаться создать пользователя с теми же данными"):
            second_response = create_user(payload)

        with allure.step("Проверить ошибку дублирования пользователя"):
            assert second_response.status_code == StatusCode.FORBIDDEN
            assert second_response.json().get("success") == False
            assert second_response.json().get("message") == TextResponse.USER_ALREADY_EXISTS

        with allure.step("Очистка через фикстуру"):
            # Удаляем первого пользователя
            if first_response.status_code == StatusCode.OK:
                token = first_response.json()["accessToken"]
                delete_user(token)

    @allure.title('Создание пользователя без имени')
    def test_create_user_without_name_should_fail(self, create_new_user):
        """
        Тест проверяет ошибку при создании пользователя без имени.
        """
        with allure.step("Подготовить данные пользователя без имени"):
            payload = Person.create_user_without_name()

        with allure.step("Вызвать метод create_user без имени"):
            response = create_user(payload)

        with allure.step("Проверить ошибку отсутствия обязательного поля"):
            assert response.status_code == StatusCode.FORBIDDEN
            assert response.json().get("success") == False
            assert response.json().get("message") == TextResponse.MISSING_FIELDS



    @allure.title('Создание пользователя без email')
    def test_create_user_without_email_should_fail(self, create_new_user):
        """
        Тест проверяет ошибку при создании пользователя без email.
        """
        with allure.step("Подготовить данные пользователя без email"):
            payload = Person.create_user_without_email()

        with allure.step("Вызвать метод create_user без email"):
            response = create_user(payload)

        with allure.step("Проверить ошибку отсутствия обязательного поля"):
            assert response.status_code == StatusCode.FORBIDDEN
            assert response.json().get("success") == False
            assert response.json().get("message") == TextResponse.MISSING_FIELDS



    @allure.title('Создание пользователя без пароля')
    def test_create_user_without_password_should_fail(self, create_new_user):
        """
        Тест проверяет ошибку при создании пользователя без пароля.
        """
        with allure.step("Подготовить данные пользователя без пароля"):
            payload = Person.create_user_without_password()

        with allure.step("Вызвать метод create_user без пароля"):
            response = create_user(payload)

        with allure.step("Проверить ошибку отсутствия обязательного поля"):
            assert response.status_code == StatusCode.FORBIDDEN
            assert response.json().get("success") == False
            assert response.json().get("message") == TextResponse.MISSING_FIELDS

