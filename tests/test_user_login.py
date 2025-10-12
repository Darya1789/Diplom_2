import pytest
from helper import GenerateData
from methods.users import UsersMethods
from data import ExpectedData
import allure

@allure.suite('API тесты')
@allure.sub_suite('Тесты логина пользователя')
class TestUserLogin:

    @allure.title('Проверка логина существующего пользователя')
    @allure.description('Создаем пользователя, отправляем запрос на логин')
    def test_user_login(self, user_for_login):
        user_methods = UsersMethods()
        with allure.step('Создаем пользователя'):
            user_for_login = user_for_login
        with allure.step('Отправляем запрос на логин пользователя'):
            response = user_methods.login_user(user_for_login[1])
        with allure.step('Проверяем код ответа'):
            assert response.status_code == 200
        with allure.step('Проверяем параментр success в тексте ответа'):
            assert 'success' in response.json()
            assert response.json()['success'] == True
        with allure.step('Проверяем наличие токена в тексте ответа'):
            assert 'accessToken' in response.json()

    @allure.title('Проверка логина существующего пользователя без параметра {arg}')
    @allure.description('Создаем пользователя, обнуляем параметр, отправляем запрос на логин ')
    @pytest.mark.parametrize('arg', ['email', 'password'])
    def test_user_login_without_args(self, arg, user_for_login):
        user_methods = UsersMethods()
        with allure.step('Создаем пользователя'):
            user = user_for_login[1]
        with allure.step(f'Обнуляем параметр {arg}'):
            user[f'{arg}'] = ''
        with allure.step('Отправляем запрос на логин пользователя'):
            response = user_methods.login_user(user)
        with allure.step('Проверяем код ответа'):
            assert response.status_code == 401, f'Expected code: 401. Actual code: {response.status_code}'
        with allure.step('Проверяем параментр success в тексте ответа'):
            assert 'success' in response.json()
            assert response.json()['success'] == False
        with allure.step('Проверяем сообщение об ошибке в тексте ответа'):
            assert response.json()['message'] == ExpectedData.TEXT_USER_INCORRECT_LOGIN_PASSWORD

    @allure.title('Проверка логина существующего пользователя c неверным параметром {arg}')
    @allure.description('Создаем пользователя, изменяем один параметр на неверный, отправляем запрос на логин')
    @pytest.mark.parametrize('arg', ['email', 'password'])
    def test_user_login_with_incorrect_arg(self, arg, user_for_login):
        user_methods = UsersMethods()
        with allure.step('Создаем пользователя'):
             user = user_for_login[1]
        with allure.step(f'Изменяем параметр {arg} на неверный'):
            user[f'{arg}'] = 'incorrect'
        with allure.step('Отправляем запрос на логин пользователя'):
            response = user_methods.login_user(user)
        with allure.step('Проверяем код ответа'):
            assert response.status_code == 401, f'Expected code: 401. Actual code: {response.status_code}'
        with allure.step('Проверяем параментр success в тексте ответа'):
            assert 'success' in response.json()
            assert response.json()['success'] == False
        with allure.step('Проверяем сообщение об ошибке в тексте ответа'):
            assert response.json()['message'] == ExpectedData.TEXT_USER_INCORRECT_LOGIN_PASSWORD