import requests
from urls import Urls

class OrdersMethods:

    def get_ingredients(self):
        response = requests.get(Urls.GET_INGREDIENTS)
        return response

    def create_order(self, token, ingredients):
        header = {'Authorization':  f'Bearer {token}'}
        payload_data = {'ingredients' : ingredients}
        response = requests.post(Urls.CREATE_ORDER_URL, headers = header, data = payload_data)
        return response