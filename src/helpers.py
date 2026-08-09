import random
import string
import allure


@allure.step("Сгенерировать случайную строку")
def generate_random_string(length=8):
    letters = string.ascii_lowercase
    return "".join(random.choice(letters) for _ in range(length))


@allure.step("Сгенерировать данные пользователя")
def generate_user_data():
    suffix = generate_random_string(8)
    return {
        "email": f"test_{suffix}@example.com",
        "password": f"Pass{generate_random_string(8)}1",
        "name": f"Test{suffix}"
    }
