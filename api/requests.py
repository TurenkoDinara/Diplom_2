import requests
from api.endpoints import Endpoints
from data.status_code import StatusCode
from data.messages import TextResponse


def create_user(payload: dict):
    """Создание пользователя."""
    response = requests.post(Endpoints.REGISTER_USER_URL, json=payload)
    return response


def login_user(payload: dict):
    """Авторизация пользователя."""
    response = requests.post(Endpoints.LOGIN_USER_URL, json=payload)
    return response


def delete_user(access_token: str):
    """Удаление пользователя по токену."""
    headers = {"Authorization": f"Bearer {access_token}"}
    response = requests.delete(Endpoints.DELETE_USER_URL, headers=headers)
    return response


def create_order(payload: dict, access_token: str = None):
    """Создание заказа."""
    headers = {}
    if access_token:
        headers["Authorization"] = f"Bearer {access_token}"

    response = requests.post(Endpoints.CREATE_ORDER_URL, json=payload, headers=headers)
    return response


def get_ingredients():
    """Получение списка ингредиентов."""
    response = requests.get(Endpoints.GET_INGREDIENTS_URL)
    return response


# Вспомогательные методы для валидации
def is_user_created_successfully(response):
    return (response.status_code == StatusCode.OK
            and response.json().get("success") is True)


def is_ingredients_valid(response):
    return (response.status_code == StatusCode.OK
            and "data" in response.json())