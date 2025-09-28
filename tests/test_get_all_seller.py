import allure
import pytest


@allure.feature("Получение всех продавцов")
@allure.story("Проверка наличия нового продавца в списке всех продавцов")
@allure.tag("Positive")
def test_get_all_seller_continue_created(grpc_client, create_seller):
    with allure.step("Создаем нового продавца"):
        _, seller_id = create_seller

    with allure.step("Получаем список всех продавцов"):
        sellers = grpc_client.get_all_seller()

    with allure.step("Проверяем что новый продавец есть в списке всех"):
        seller_ids = [s.id for s in sellers]
        assert seller_id in seller_ids, f"Продавца с ID: {seller_id} нет в списке всех продавцов"
