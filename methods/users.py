import json
import requests
from urls import Urls

class UsersMethods:
    def register_user(self, user):
        response = requests.post(Urls.REGISTER_USER_URL, json = user)
        return response

    def login_user(self, user):
        response = requests.post(Urls.LOGIN_USER_URL, json = user)
        return response

    def delete_user(self, token, user):
        header = {"Authorization" : token}
        payload = json.dumps(user)
        response = requests.delete(Urls.DELETE_USER_URL, headers = header, data = payload)
        return response