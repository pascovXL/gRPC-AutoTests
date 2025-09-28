import pytest
import allure
import grpc
from helpers.untils import prepare_custom_user_data


@allure.feature("Создание продавца")
@allure.story("Проверка создания продавца с валидными данными")
@allure.tag("Positive")
def test_create_seller_with_validate_data(grpc_client, user_data):
    with allure.step("Создаем продавца с валидными данными"):
        response = grpc_client.create_seller(user_data)
    with allure.step("Проверяем валидный ответ сервера"):
        assert response.seller_id > 0, (f"Ожидался положительный seller_id, "
                                        f"но получен {response.seller_id}")


@allure.feature("Создание продавца")
@allure.story("Проверка создания продавца с невалидным номером телефона")
@allure.tag("Negative")
# @allure.title("Неверный телефон: {value}")
@pytest.mark.parametrize("value", [
    pytest.param("+7943432116", id="number length 11"),
    pytest.param("+794343211633", id="number length 13"),
    pytest.param("+794abcd1633", id="number with chars"),
    pytest.param("+7", id="only +7")
])
def test_create_seller_with_invalid_phone_data(grpc_client, user_data, value):
    with allure.step("Создаем тестовые данные"):
        with allure.step(f"Меняем значение поля phone на {value}"):
            test_data = prepare_custom_user_data(user_data, {"phone": value})

    with allure.step("Попытка создания пользователя с невалидным телефоном"):
        with allure.step(f"Отправляем запрос на сервер с невалидным телефоном: {value}"):
            with pytest.raises(grpc.RpcError) as except_info:
                grpc_client.create_seller(test_data)

    with allure.step("Проверяем что сервер вернул ошибку INVALID_ARGUMENT"):
        assert except_info.value.code() == grpc.StatusCode.INVALID_ARGUMENT, (f"Ожидалась ошибка INVALID_ARGUMENT, "
                                                                              f"но получили: {except_info.value.code}, "
                                                                              f"Сообщение: {except_info.value.details()}")


@allure.feature("Создание продавца")
@allure.story("Проверка создания продавца с невалидной почтой")
@allure.tag("Negative")
# @allure.title("Неверная почта: {value}")
@pytest.mark.parametrize("value", [
    pytest.param("testexample.com", id="email not @"),
    pytest.param("test@examplecom", id="email not ."),
    pytest.param("test@example.c", id="char after the dot are less than 2"),
    pytest.param("", id="empty email")
])
def test_create_seller_with_invalid_email_data(grpc_client, user_data, value):
    with allure.step("Создаем тестовые данные"):
        with allure.step(f"Меняем значение поля email на {value}"):
            test_data = prepare_custom_user_data(user_data, {"email": value})

    with allure.step("Попытка создания продавца с невалидной почтой"):
        with allure.step(f"Отправляем запрос на сервер с невалидной почтой: {value}"):
            with pytest.raises(grpc.RpcError) as except_info:
                grpc_client.create_seller(test_data)

    with allure.step("Проверяем что сервер вернул ошибку INVALID_ARGUMENT"):
        assert except_info.value.code() == grpc.StatusCode.INVALID_ARGUMENT, (f"Ожидалась ошибка INVALID_ARGUMENT, "
                                                                              f"но получили: {except_info.value.code}, "
                                                                              f"Сообщение: {except_info.value.details()}")


@allure.feature("Создание продавца")
@allure.story("Проверка создания продавца с невалидным инн")
@allure.tag("Negative")
# @allure.title("Неверный инн: {value}")
@pytest.mark.parametrize("value", [
    pytest.param(131151132, id="inn length 9"),
    pytest.param(13115113215, id="inn length 11")
])
def test_create_seller_with_invalid_inn_data(grpc_client, user_data, value):
    with allure.step("Создаем тестовые данные"):
        with allure.step(f"Меняем значение поля inn на {value}"):
            test_data = prepare_custom_user_data(user_data, {"inn": value})

    with allure.step("Попытка создания продавца с невалидным инн"):
        with allure.step(f"Отправляем запрос на сервер с невалидным инн: {value}"):
            with pytest.raises(grpc.RpcError) as except_info:
                grpc_client.create_seller(test_data)

    with allure.step("Проверяем что сервер вернул ошибку INVALID_ARGUMENT"):
        assert except_info.value.code() == grpc.StatusCode.INVALID_ARGUMENT, (f"Ожидалась ошибка INVALID_ARGUMENT, "
                                                                              f"но получили: {except_info.value.code}, "
                                                                              f"Сообщение: {except_info.value.details()}")


@allure.feature("Создание продавца")
@allure.story("Проверка создания продавца с невалидным БИК")
@allure.tag("Negative")
# @allure.title("Неверный БИК: {value}")
@pytest.mark.parametrize("value", [
    pytest.param(15948726, id="bik length 8"),
    pytest.param(1594872699, id="bik length 10")
])
def test_create_seller_with_invalid_bik_data(grpc_client, user_data, value):
    with allure.step("Создаем тестовые данные"):
        with allure.step(f"Меняем значение поля bik на {value}"):
            test_data = prepare_custom_user_data(user_data, {"bik": value})

    with allure.step("Попытка создания продавца с невалидным БИК"):
        with allure.step(f"Отправляем запрос на сервер с невалидным БИК: {value}"):
            with pytest.raises(grpc.RpcError) as except_info:
                grpc_client.create_seller(test_data)

    with allure.step("Проверяем что сервер вернул ошибку INVALID_ARGUMENT"):
        assert except_info.value.code() == grpc.StatusCode.INVALID_ARGUMENT, (f"Ожидалась ошибка INVALID_ARGUMENT, "
                                                                              f"но получили: {except_info.value.code}, "
                                                                              f"Сообщение: {except_info.value.details()}")


@allure.feature("Создание продавца")
@allure.story("Проверка создания продавца с повторным инн")
@allure.tag("Negative")
def test_create_seller_with_existing_inn(grpc_client, user_data):
    with allure.step("Создаем данные для первого продавца"):
        first_test_data = user_data

    with allure.step("Сохраняем инн первого продавца"):
        existing_inn = first_test_data["inn"]

    with allure.step(f"Создаем первого продавца с инн: {existing_inn}"):
        response = grpc_client.create_seller(first_test_data)
        with allure.step("Проверяем что первый продавец создался успешно"):
            assert response.seller_id > 0
    with allure.step(f"Попытка создать второго продавца с таким же инн: {existing_inn}"):
        second_test_data = prepare_custom_user_data(user_data, {"inn": existing_inn})
        with pytest.raises(grpc.RpcError) as except_info:
            grpc_client.create_seller(second_test_data)

    with allure.step("Проверяем что сервер вернул ошибку ALREADY_EXISTS при создании продавца с таким же инн"):
        assert except_info.value.code() == grpc.StatusCode.ALREADY_EXISTS, (f"Ожидалась ошибка INVALID_ARGUMENT, "
                                                                            f"но получили: {except_info.value.code}, "
                                                                            f"Сообщение: {except_info.value.details()}")
