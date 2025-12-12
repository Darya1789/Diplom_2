from helper import GenerateData
from data import ExpectedData
from methods.users import UsersMethods
import pytest
import allure

@allure.suite('API тесты')
@allure.sub_suite('Тесты регистрации пользователя')
class TestRegisterUser:

    @allure.title('Проверка регистрация пользователя с тремя обязательными параметрами')
    @allure.description('Генерируем данные для регистрация пользователя: email, password, name. Отправляем запрос на регистрацию')
    def test_register_user(self,  user_for_reg):
        user_methods = UsersMethods()
        with allure.step('Генерируем данные пользователя для регистрации'):
            user_for_reg = user_for_reg
        with allure.step('Отправляем запрос нарегистрацию пользователя'):
            response = user_methods.register_user(user_for_reg[0])
        with allure.step('Проверяем код ответа'):
            assert response.status_code == 200
        with allure.step('Проверяем параментр success в тексте ответа'):
            assert 'success' in response.json()
            assert response.json()['success'] == True
        with allure.step('Проверяем наличие токена в тексте ответа'):
            assert 'accessToken' in response.json()

    @allure.title('Проверка регистрации уже зарегистрированного пользователя')
    @allure.description('Генерируем данные для регистрации пользоватея,регистрируем пользователя, отправляем повторный запрос на регистрацию пользователя')
    def test_register_user_exist(self, user_for_reg):
        user_methods = UsersMethods()
        with allure.step('Отправляем запрос на регистрацию пользователя'):
            user_methods.register_user(user_for_reg[0])
        with allure.step('Повторная отправка запроса на регистрацию пользователя'):
            response = user_methods.register_user(user_for_reg[0])
        with allure.step('Проверяем код ответа'):
            assert response.status_code == 403
        with allure.step('Проверяем параментр success в тексте ответа'):
            assert 'success' in response.json()
            assert response.json()['success'] == False
        with allure.step('Проверяем сообщение об ошибке в тексте ответа'):
            assert response.json()['message'] == ExpectedData.TEXT_USER_EXIST

    @allure.title('Проверка регистрации пользователя без обязательного параметра {param}')
    @allure.description('Генерируем данные для пользователя, обнуляем один обязательный параметр, отправляем запрос на регистрацию')
    @pytest.mark.parametrize('param', ['email', 'password', 'name'])
    def tests_refister_user_without_email(self, param):
        user_methods = UsersMethods()
        with allure.step('Генерируем данные для регистрации пользователя'):
            user = GenerateData.generate_user()[0]
        with allure.step(f'Обнуляем параметр {param}'):
            user[f'{param}'] = ''
        with allure.step('Отправляем запрос на регистрацию пользователя'):
            response = user_methods.register_user(user)
        with allure.step('Проверяем код ответа'):
            assert response.status_code == 403
        with allure.step('Проверяем параментр success в тексте ответа'):
            assert 'success' in response.json()
            assert response.json()['success'] == False
        with allure.step('Проверяем сообщение об ошибке в тексте ответа'):
            assert response.json()['message'] == ExpectedData.TEXT_USER_INCORRECT_ARGS
