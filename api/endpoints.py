class Endpoints:

    BASE_URL = "https://stellarburgers.education-services.ru"

    """Создание заказа"""
    CREATE_ORDER_URL = f'{BASE_URL}/api/orders'

    """Получение данных об ингредиентах"""
    GET_INGREDIENTS_URL = f'{BASE_URL}/api/ingredients'

    """Создание пользователя"""
    REGISTER_USER_URL = f'{BASE_URL}/api/auth/register'

    """Авторизация пользователя"""
    LOGIN_USER_URL = f'{BASE_URL}/api/auth/login'

    """Выход пользователя"""
    LOGOUT_USER_URL = f'{BASE_URL}/api/auth/logout'

    """Обновление токена"""
    TOKEN_UPDATE_URL = f'{BASE_URL}/api/auth/token'

    """Авторизация пользователя"""
    DELETE_USER_URL = f'{BASE_URL}/api/auth/user'