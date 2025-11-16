import allure
import pytest
from api.requests import create_order, create_user, delete_user, get_ingredients
from helpers.helpers import Ingredients, Person
from data.status_code import StatusCode
from data.messages import TextResponse


class TestCreateOrder:

    @allure.title('Проверка создания заказа авторизованным пользователем')
    def test_create_order_with_auth_is_created(self):
        # Создаем пользователя
        payload = Person.create_data_correct_user()
        user_response = create_user(payload)

        if user_response.status_code == StatusCode.FORBIDDEN:
            pytest.skip("Пользователь уже существует")

        assert user_response.status_code == StatusCode.OK
        assert user_response.json().get("success") == True

        # Получаем токен и чистим его от Bearer если нужно
        token = user_response.json()["accessToken"]
        if token.startswith('Bearer '):
            token = token.replace('Bearer ', '')

        # Получаем реальные ингредиенты
        ingredients_response = get_ingredients()
        assert ingredients_response.status_code == StatusCode.OK
        real_ingredients = ingredients_response.json()["data"]
        assert len(real_ingredients) > 0

        # Берем первые 2 реальных ингредиента
        real_ingredient_ids = [real_ingredients[0]["_id"], real_ingredients[1]["_id"]]
        order_payload = {"ingredients": real_ingredient_ids}

        response = create_order(order_payload, token)

        assert response.status_code == StatusCode.OK
        assert response.json().get("success") == True

        # Очистка
        delete_user(token)

    @allure.title('Проверка создания заказа без авторизации')
    def test_create_order_without_auth_is_created(self):
        # Получаем реальные ингредиенты
        ingredients_response = get_ingredients()
        assert ingredients_response.status_code == StatusCode.OK
        real_ingredients = ingredients_response.json()["data"]
        assert len(real_ingredients) > 0

        # Берем первые 2 реальных ингредиента
        real_ingredient_ids = [real_ingredients[0]["_id"], real_ingredients[1]["_id"]]
        order_payload = {"ingredients": real_ingredient_ids}

        response = create_order(order_payload)

        assert response.status_code == StatusCode.OK
        assert response.json().get("success") == True

    @allure.title('Проверка создания заказа с ингредиентами')
    def test_create_order_with_ingredients_is_created(self):
        # Получаем реальные ингредиенты
        ingredients_response = get_ingredients()
        assert ingredients_response.status_code == StatusCode.OK
        real_ingredients = ingredients_response.json()["data"]
        assert len(real_ingredients) > 0

        # Берем первые 2 реальных ингредиента
        real_ingredient_ids = [real_ingredients[0]["_id"], real_ingredients[1]["_id"]]
        order_payload = {"ingredients": real_ingredient_ids}

        response = create_order(order_payload)

        assert response.status_code == StatusCode.OK
        assert response.json().get("success") == True

    @allure.title('Проверка создания заказа без ингредиентов')
    def test_create_order_without_ingredients_should_fail(self):
        response = create_order(Ingredients.incorrect_ingredients_data_without_filling)

        assert response.status_code == StatusCode.BAD_REQUEST
        assert response.json().get("message") == TextResponse.ORDER_MISSING_INGREDIENTS

    @allure.title('Проверка создания заказа с неверным хешем ингредиентов')
    def test_create_order_with_invalid_ingredients_should_fail(self):
        response = create_order(Ingredients.incorrect_ingredients_data_hash)

        assert response.status_code == StatusCode.INTERNAL_SERVER_ERROR
        assert "Internal Server Error" in response.text