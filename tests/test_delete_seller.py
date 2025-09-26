import grpc
import pytest
import allure


@allure.feature("Удаление продавца")
@allure.story("Проверка успешного удаления продавца")
@allure.tag("Positive")
def test_delete_seller(grpc_client, create_seller):
    _, seller_id = create_seller
    grpc_client.delete_seller(seller_id=seller_id)

    with pytest.raises(grpc.RpcError) as except_info:
        grpc_client.get_seller(seller_id=seller_id)

    with allure.step("Проверяем что сервер после удаления возвращает ошибку NOT_FOUND через метод Get"):
        assert except_info.value.code() == grpc.StatusCode.NOT_FOUND


@allure.feature("Удаление продавца")
@allure.story("Проверка удаления несуществующего продавца")
@allure.tag("Negative")
def test_delete_seller_with_exist(grpc_client, create_seller):
    _, seller_id = create_seller
    seller_id = seller_id + 100

    with pytest.raises(grpc.RpcError) as except_info:
        grpc_client.delete_seller(seller_id=seller_id)

    allure.step("Проверяем что сервер вернул ошибку NOT_FOUND")
    assert except_info.value.code() == grpc.StatusCode.NOT_FOUND
