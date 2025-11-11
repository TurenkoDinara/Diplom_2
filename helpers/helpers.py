from faker import Faker
from data.status_code import StatusCode
from data.messages import TextResponse


class Person:
    """Класс для работы с данными пользователя"""

    @staticmethod
    def create_data_correct_user():
        """Создать пользователя со всеми валидными данными"""
        faker = Faker('ru_RU')
        data = {
            "email": faker.email(),
            "password": faker.password(),
            "name": faker.first_name()
        }
        return data

    @staticmethod
    def create_user_without_email():
        """Создать пользователя без email"""
        faker = Faker('ru_RU')
        data = {
            "password": faker.password(),
            "name": faker.first_name()
        }
        return data

    @staticmethod
    def create_user_without_password():
        """Создать пользователя без пароля"""
        faker = Faker('ru_RU')
        data = {
            "email": faker.email(),
            "name": faker.first_name()
        }
        return data

    @staticmethod
    def create_user_without_name():
        """Создать пользователя без имени"""
        faker = Faker('ru_RU')
        data = {
            "email": faker.email(),
            "password": faker.password(),
        }
        return data

    @staticmethod
    def test_validate_user_created(response):
        """Валидация успешного создания пользователя"""
        return (response.status_code == StatusCode.OK
                and response.json().get("success") is True)

    @staticmethod
    def test_validate_user_already_exists(response):
        """Валидация ошибки дублирования пользователя"""
        return (response.status_code in (StatusCode.FORBIDDEN, StatusCode.BAD_REQUEST)
                and response.json().get("message") == TextResponse.USER_ALREADY_EXISTS)


class Ingredients:
    """Класс для работы с данными ингредиентов"""

    correct_ingredients_data = {
        "ingredients": ["61c0c5a71d1f82001bdaaa6d", "61c0c5a71d1f82001bdaaa72", "61c0c5a71d1f82001bdaaa72"]
    }

    incorrect_ingredients_data_hash = {
        "ingredients": ["abc112345", "3254xyz"]
    }

    incorrect_ingredients_data_without_filling = {
        "ingredients": []
    }