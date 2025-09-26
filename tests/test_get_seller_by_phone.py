import allure


@allure.feature("Получение продавца по номеру телефона")
@allure.story("Проверка получения продавца по существующему номеру")
@allure.tag("Positive")
def test_get_seller_by_phone(grpc_client, create_seller):
    test_data, seller_id = create_seller
    phone = test_data["phone"]
    response = grpc_client.get_seller_by_phone(phone=phone)
    with allure.step("Проверяем что сервер вернул нужного продавца"):
        assert response.total_count == 1
        assert len(response.sellers) == 1
        assert response.sellers[0].id == seller_id


@allure.feature("Получение продавца по номеру телефона")
@allure.story("Проверка получения продавца по несуществующему номеру")
@allure.tag("Negative")
def test_get_seller_by_not_existing_phone(grpc_client):
    response = grpc_client.get_seller_by_phone(phone="+75541")
    with allure.step("Проверяем что сервер вернул 0 продавцов"):
        assert response.total_count == 0
        assert len(response.sellers) == 0
