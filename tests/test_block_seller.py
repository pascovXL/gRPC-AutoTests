import grpc
import pytest
import allure


@allure.feature("Блокировка продавца")
@allure.story("Проверка успешного блокирования продавца")
@allure.tag("Positive")
@pytest.mark.parametrize("is_blocked", [
    True,
    True,
    False,
    False
])
def test_block_seller(grpc_client, create_seller, is_blocked):
    _, seller_id = create_seller
    grpc_client.block_seller(seller_id=seller_id, is_blocked=is_blocked)
    response = grpc_client.get_seller(seller_id=seller_id)
    with allure.step("Проверяем что статус is_blocked поменялся правильно"):
        assert response.is_blocked == is_blocked


@allure.feature("Блокировка продавца")
@allure.story("Проверка блокировки несуществующего продавца")
@allure.tag("Negative")
def test_block_seller_with_exist(grpc_client, create_seller):
    _, seller_id = create_seller
    seller_id = seller_id + 100

    with pytest.raises(grpc.RpcError) as except_info:
        grpc_client.block_seller(seller_id=seller_id, is_blocked=True)

    with allure.step("Проверяем что сервер вернул ошибку NOT_FOUND"):
        assert except_info.value.code() == grpc.StatusCode.NOT_FOUND


@pytest.mark.parametrize("is_blocked", [
    True,
    False
])
def test_double_block_seller(grpc_client, create_seller, is_blocked):
    _, seller_id = create_seller
