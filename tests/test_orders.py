from methods.orders import OrdersMethods
from data import IngredientsHash
from data import ExpectedData
import allure

@allure.suite('API тесты')
@allure.sub_suite('Тесты создания заказа')
class TestOrders:

    @allure.title("Проверка создания заказа с авторизованным пользователем и с ингредиентами")
    @allure.description('Создаем пользователя, авторизуем пользователя, создаем заказ с ингредиентами')
    def test_create_order_with_auth(self, user_after_login):
        order_methods = OrdersMethods()
        with allure.step('Создаем и авторизуем пользователя'):
            data_user = user_after_login
        with allure.step('Получаем токен после логирования'):
            token = data_user.get('accessToken')[7:]
        with allure.step('Создаем список хэшей ингредиентов'):
            ingredient = [IngredientsHash.BUN, IngredientsHash.FILLING, IngredientsHash.SAUCE]
        with allure.step('Отправляем запрос на создание закза'):
            response = order_methods.create_order(token, ingredient)
        with allure.step('Проверяем код ответа'):
            assert response.status_code == 200
        with allure.step('Проверяем параментр success в тексте ответа'):
            assert 'success' in response.json()
            assert response.json().get('success') == True
        with allure.step('Проверяем Наличие параментров name и order в сообщении ответа'):
            assert "name" in response.json()
            assert 'order' in response.json()

    @allure.title('Проверка создания заказа без авторизации')
    @allure.description('Создаем заказ с ингредиентами без создания и логирования пользователя. отправка запроса без токена')
    def test_create_order_without_auth(self):
        order_methods = OrdersMethods()
        with allure.step('Определяем пустой токен'):
            token = ''
        with allure.step('Создаем список хешей ингредиентов'):
            ingredient = [IngredientsHash.BUN, IngredientsHash.FILLING, IngredientsHash.SAUCE]
        with allure.step('Отправляем запрос на создание заказа с пустым токен и существующими хешами'):
            response = order_methods.create_order(token, ingredient)
        with allure.step('Проверяем код ответа'):
            assert response.status_code == 401, f'Expected code: 401. Actual code: {response.status_code}'
        with allure.step('Проверяем параметр success в тексте ответа '):
            assert 'success' in response.json()
            assert response.json().get('success') == False
        with allure.step('Проверяем сообщение об ошибке'):
            assert response.json()['message'] == ExpectedData.TEXT_UNATHORIZATION

    @allure.title('Проверка создания заказа без ингредиентов')
    @allure.description('Создаем пользователя, авторизуем, отправляем запрос на создание заказа с упстым списком ингредиентов')
    def test_create_order_witout_ingredients(self, user_after_login):
        order_methods = OrdersMethods()
        with allure.step('Создаем и логиним пользователя'):
            data_user = user_after_login
        with allure.step('Получаем токен авторизации после логина пользователя'):
            token = data_user['accessToken'][7:]
        with allure.step('Создаем пустой список хешей ингредиентов'):
            ingredient = []
        with allure.step('Отправляем запрос на создание заказа с токеном авторизации и пустым списком ингредиентов'):
            response = order_methods.create_order(token, ingredient)
        with allure.step('Проверяем код ответа'):
            assert response.status_code == 400
        with allure.step('Проверяем параметр success в тексте ответа '):
            assert 'success' in response.json()
            assert response.json().get('success') == False
        with allure.step('Проверяем сообщение об ошибке'):
            assert response.json()['message'] == ExpectedData.TEXT_WITHOUT_INGREDIENTS

    @allure.title('Проверка создания заказа с несуществующим хешем ингредиентов')  
    @allure.description('Создаем пользователя, логируем пользователя, отправляем запрос на созданием заказа со списокм несуществующих хешей')  
    def test_create_with_invalid_hash_ingredient(self, user_after_login):
        order_methods = OrdersMethods()
        with allure.step('Создаем и логиним пользователя'):
            data_user = user_after_login
        with allure.step('Получаем токен после логирования'):
            token = data_user['accessToken'][7:]
        with allure.step('Создаем список ингредиентов с несуществующими хешами'):
            ingredient = [IngredientsHash.INVALID_HASH_BUN, IngredientsHash.INVALID_HASH_SAUCE]
        with allure.step('Отправляем запрос на создание заказа с токеном авторизации и несуществующими хешами ингредиентов'):
            response = order_methods.create_order(token, ingredient)
        with allure.step('Проверяем код ответа'):
            assert response.status_code == 500, f'Expected code: 500. Actual code: {response.status_code}'
  