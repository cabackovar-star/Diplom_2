import random
import string


def generate_random_string(length=10):
    return ''.join(random.choice(string.ascii_lowercase) for _ in range(length))


def generate_user_data():
    random_str = generate_random_string(6)
    return {
        "email": f"user_{random_str}@yandex.ru",
        "password": "password123",
        "name": f"User_{random_str}"
    }