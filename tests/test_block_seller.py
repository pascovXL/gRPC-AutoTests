import grpc
import pytest
import allure


@allure.feature("Блокировка продавца")
@allure.story("Проверка успешного блокирования продавца")
@allure.tag("Positive")
@pytest.mark.parametrize("is_blocked", [
    pytest.param(True, id="block_true"),
    pytest.param(False, id="block_false")
])
def test_block_seller(grpc_client, create_seller, is_blocked):
    _, seller_id = create_seller
    with allure.step("Блокировка/Разблокировка продавца:"):
        with allure.step(f"Выполняем {'блокировку' if is_blocked else 'разблокировку'} продавца"):
            grpc_client.block_seller(seller_id=seller_id, is_blocked=is_blocked)

        with allure.step("Получаем информацию о продавце"):
            response = grpc_client.get_seller(seller_id=seller_id)

        with allure.step("Проверяем что статус is_blocked поменялся правильно"):
            assert response.is_blocked == is_blocked, \
                (f"Ожидаемый статус {is_blocked}, "
                 f"но получили {response.is_blocked}")


@allure.feature("Блокировка продавца")
@allure.story("Проверка блокировки несуществующего продавца")
@allure.tag("Negative")
def test_block_seller_with_exist(grpc_client, create_seller):
    _, seller_id = create_seller
    with allure.step("Подготовка тестовых данных"):
        with allure.step("Создаем несуществующий ID продавца"):
            seller_id = seller_id + 100

    with allure.step(f"Попытка заблокировать не существующего продавца с ID {seller_id}"):
        with pytest.raises(grpc.RpcError) as except_info:
            grpc_client.block_seller(seller_id=seller_id, is_blocked=True)

    with allure.step("Проверяем что сервер вернул ошибку NOT_FOUND"):
        assert except_info.value.code() == grpc.StatusCode.NOT_FOUND, \
            (f"Ожидалась ошибка NOT_FOUND,"
             f" но получили {except_info.value.code}")


@allure.feature("Блокировка продавца")
@allure.story("Проверка задать такой же тип блокировки продавца")
@allure.tag("Negative")
@pytest.mark.parametrize("is_blocked", [
    pytest.param(True, id="double_block_true"),
    pytest.param(False, id="double_block_false")
])
def test_double_block_seller(grpc_client, create_seller, is_blocked):
    _, seller_id = create_seller
    with allure.step(f"Первичная установка статуса блокировки на {is_blocked}"):
        grpc_client.block_seller(seller_id=seller_id, is_blocked=is_blocked)

    with allure.step(f"Повторная установка статуса блокировки на {is_blocked}"):
        grpc_client.block_seller(seller_id=seller_id, is_blocked=is_blocked)

    with allure.step("Получаем информацию о статусе блокировки"):
        response = grpc_client.get_seller(seller_id=seller_id)

    with allure.step("Проверяем что статус is_blocked поменялся правильно"):
        assert response.is_blocked == is_blocked, \
            (f"Ожидаемый статус: {is_blocked},"
             f"Фактический результат: {response.is_blocked}")
