import allure
import requests

BASE_URL = "http://5.181.109.28:9090/api/v3"

@allure.feature("Pet")
class TestPet:
    @allure.title("Добавление нового питомца")
    def test_add_new_pet(self):
        pet_data = {
            "id": 1,
            "name": "Buddy",
            "status": "available"
        }

        with allure.step("Подготовка данных для создания питомца"):
            allure.attach(str(pet_data), "Данные питомца", allure.attachment_type.JSON)

        with allure.step("Отправка POST-запроса на /pet с подготовленными данными"):
            response = requests.post(url=f"{BASE_URL}/pet", json=pet_data)

        with allure.step("Проверка статуса ответа"):
            assert response.status_code == 200, f"Код ответа не совпал с ожидаемым. Получен: {response.status_code}"

        with allure.step("Проверка содержимого ответа"):
            response_data = response.json()
            assert response_data["id"] == pet_data["id"], "ID питомца не совпадает"
            assert response_data["name"] == pet_data["name"], "Имя питомца не совпадает"
            assert response_data["status"] == pet_data["status"], "Статус питомца не совпадает"




