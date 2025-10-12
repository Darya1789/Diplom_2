from urllib import request
from methods.users import UsersMethods
from methods.orders import OrdersMethods
from helper import GenerateData
import pytest
from urls import Urls
import allure


@pytest.fixture()
def user_methods():
    return UsersMethods()


@pytest.fixture()
def order_methods():
    return OrdersMethods()


@pytest.fixture()
def user_for_reg():
    user_methods = UsersMethods()
    user_reg, user_log = GenerateData.generate_user()
    yield user_reg, user_log
    response = user_methods.login_user(user_log)
    response_data = response.json()
    if 'accessToken' in response_data:
        auth_token = response_data["accessToken"][7:]
        user_methods.delete_user(auth_token, user_log)


@pytest.fixture()
def user_for_login(user_for_reg):
    user_methods = UsersMethods()
    user_methods.register_user(user_for_reg[0])
    return user_for_reg


@pytest.fixture()
def user_after_login(user_for_reg):
    user_methods = UsersMethods()
    user_methods.register_user(user_for_reg[0])
    response = user_methods.login_user(user_for_reg[1])
    return response.json()