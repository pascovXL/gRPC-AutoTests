import allure


@allure.feature("Получение всех продавцов")
@allure.story("Проверка наличия нового продавца в спике всех продавцов")
@allure.tag("Positive")
def test_get_all_seller_continue_created(grpc_client, create_seller):
    _, seller_id = create_seller
    sellers = grpc_client.get_all_seller()

    seller_ids = [s.id for s in sellers]
    with allure.step("Проверяем что новый продавец есть в списке всех"):
        assert seller_id in seller_ids
