import pytest
import allure
import grpc

from helpers.untils import assert_seller_response


@allure.feature("Получение продавца")
@allure.story("Проверка успешного получения продавца")
@allure.tag("Positive")
def test_get_seller(grpc_client, create_seller):
    existing_data, seller_id = create_seller
    response = grpc_client.get_seller(seller_id)
    with allure.step("Проверяем корректность ответа сервера"):
        assert_seller_response(response=response, existing_data=existing_data, seller_id=seller_id)


@allure.feature("Получение продавца")
@allure.story("Проверка получения несуществующего продавца")
@allure.tag("Negative")
def test_get_seller_with_not_exist_seller(grpc_client, create_seller):
    existing_data, seller_id = create_seller
    seller_id = seller_id + 100
    with pytest.raises(grpc.RpcError) as except_info:
        grpc_client.get_seller(seller_id=seller_id)

    with allure.step("Проверяем что сервер вернул ошибку NOT_FOUND"):
        assert except_info.value.code() == grpc.StatusCode.NOT_FOUND
