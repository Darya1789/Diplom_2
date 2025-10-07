from faker import Faker
import random
import string
import time

class GenerateData:
    
    def generate_user():
        faker = Faker()
        
        # Генерируем гарантированно уникальный email
        timestamp = int(time.time() * 1000)  # текущее время в миллисекундах
        random_suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
        
        email = f"test{timestamp}{random_suffix}@example.com"
        name = faker.first_name()
        password = faker.password()  # Используем надежный пароль
        
        payload_user_registration = {
            'email': email, 
            'password': password, 
            'name': name
        }
        payload_user_login = {
            'email': email, 
            'password': password
        }
        
        return payload_user_registration, payload_user_login