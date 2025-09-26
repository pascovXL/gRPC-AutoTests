import pytest
import allure
import grpc
from helpers.untils import prepare_custom_user_data


@allure.feature("Создание продавца")
@allure.story("Проверка создания продавца с валидными данными")
@allure.tag("Positive")
def test_create_seller_with_validate_data(grpc_client, user_data):
    response = grpc_client.create_seller(user_data)
    with allure.step("Проверяем валидный ответ сервера"):
        assert response.seller_id > 0


@allure.feature("Создание продавца")
@allure.story("Проверка создания продавца с невалидным номером телефона")
@allure.tag("Negative")
@allure.title("Неверный телефон: {value}")
@pytest.mark.parametrize("field, value", [
    ("phone", "+7943432116"),
    ("phone", "+794343211633"),
    ("phone", "+794abcd1633"),
    ("phone", "+7"),
    ("phone", "79434321165")
])
def test_create_seller_with_invalid_phone_data(grpc_client, user_data, field, value):
    test_data = prepare_custom_user_data(user_data, {field: value})

    with pytest.raises(grpc.RpcError) as except_info:
        grpc_client.create_seller(test_data)

    with allure.step("Проверяем что сервер вернул ошибку INVALID_ARGUMENT"):
        assert except_info.value.code() == grpc.StatusCode.INVALID_ARGUMENT


@allure.feature("Создание продавца")
@allure.story("Проверка создания продавца с невалидной почтой")
@allure.tag("Negative")
@allure.title("Неверная почта: {value}")
@pytest.mark.parametrize("field, value", [
    ("email", "testexample.com"),
    ("email", "test@examplecom"),
    ("email", "test@example.c"),
    ("email", "")
])
def test_create_seller_with_invalid_email_data(grpc_client, user_data, field, value):
    test_data = prepare_custom_user_data(user_data, {field: value})

    with pytest.raises(grpc.RpcError) as except_info:
        grpc_client.create_seller(test_data)
    with allure.step("Проверяем что сервер вернул ошибку INVALID_ARGUMENT"):
        assert except_info.value.code() == grpc.StatusCode.INVALID_ARGUMENT


@allure.feature("Создание продавца")
@allure.story("Проверка создания продавца с невалидным инн")
@allure.tag("Negative")
@allure.title("Неверный инн: {value}")
@pytest.mark.parametrize("field, value", [
    ("inn", 131151132),
    ("inn", 13115113215)
])
def test_create_seller_with_invalid_inn_data(grpc_client, user_data, field, value):
    test_data = prepare_custom_user_data(user_data, {field: value})

    with pytest.raises(grpc.RpcError) as except_info:
        grpc_client.create_seller(test_data)

    with allure.step("Проверяем что сервер вернул ошибку INVALID_ARGUMENT"):
        assert except_info.value.code() == grpc.StatusCode.INVALID_ARGUMENT


@allure.feature("Создание продавца")
@allure.story("Проверка создания продавца с невалидным БИК")
@allure.tag("Negative")
@allure.title("Неверный БИК: {value}")
@pytest.mark.parametrize("field, value", [
    ("bik", 15948726),
    ("bik", 1594872699)
])
def test_create_seller_with_invalid_bik_data(grpc_client, user_data, field, value):
    test_data = prepare_custom_user_data(user_data, {field: value})

    with pytest.raises(grpc.RpcError) as except_info:
        grpc_client.create_seller(test_data)

    with allure.step("Проверяем что сервер вернул ошибку INVALID_ARGUMENT"):
        assert except_info.value.code() == grpc.StatusCode.INVALID_ARGUMENT


@allure.feature("Создание продавца")
@allure.story("Проверка создания продавца с повторным инн")
@allure.tag("Negative")
def test_create_seller_with_existing_inn(grpc_client, user_data):
    first_test_data = user_data
    existing_inn = first_test_data["inn"]
    response = grpc_client.create_seller(first_test_data)
    with allure.step("Проверяем создание первого продавца"):
        assert response.seller_id > 0
    second_test_data = prepare_custom_user_data(user_data, {"inn": existing_inn})
    with pytest.raises(grpc.RpcError) as except_info:
        grpc_client.create_seller(second_test_data)

    with allure.step("Проверяем что сервер вернул ошибку ALREADY_EXISTS при создании продавца с таким же инн"):
        assert except_info.value.code() == grpc.StatusCode.ALREADY_EXISTS
