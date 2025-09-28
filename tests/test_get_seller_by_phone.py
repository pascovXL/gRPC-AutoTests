import allure


@allure.feature("Получение продавца по номеру телефона")
@allure.story("Проверка получения продавца по существующему номеру")
@allure.tag("Positive")
def test_get_seller_by_phone(grpc_client, create_seller):
    with allure.step("Создаем продавца и сохраняем его данные и ID"):
        test_data, seller_id = create_seller

        with allure.step("Сохраняем телефон с данных продавца"):
            phone = test_data["phone"]

    with allure.step(f"Отправляем запрос на получение продавцов по телефону: {phone}"):
        response = grpc_client.get_seller_by_phone(phone=phone)

    with allure.step("Проверяем что сервер вернул нужного продавца"):
        assert response.total_count == 1, (f"Ожидалось total_count=1, но получено {response.total_count}/"
                                           f"Телефон для поиска {phone}, созданный seller_id = {seller_id}")
        assert len(response.sellers) == 1, (f"Ожидалось 1 продавец в ответе, но получено {len(response.sellers)}/"
                                            f"Телефон для поиска {phone}, созданный seller_id = {seller_id}")
        assert response.sellers[0].id == seller_id, (f"ID продавца не совпадает с ID созданным/"
                                                     f"Ожидаемый seller_id: {seller_id}, полученный: {response.sellers[0].id}/"
                                                     f"Телефон для поиска {phone}")


@allure.feature("Получение продавца по номеру телефона")
@allure.story("Проверка получения продавца по несуществующему номеру")
@allure.tag("Negative")
def test_get_seller_by_not_existing_phone(grpc_client):
    with allure.step(
            "Отправляем серверу запрос на получение продавца по невалидному несуществующему номеру телефона: +75541"):
        response = grpc_client.get_seller_by_phone(phone="+75541")

    with allure.step("Проверяем что сервер вернул 0 продавцов"):
        assert response.total_count == 0, (f"Ожидалось total_count=1, но получено {response.total_count}/"
                                           f"Телефон для поиска {+75541}, найденные продавцы = "
                                           f"{[s.id for s in response.sellers]}")
        assert len(response.sellers) == 0, (f"Ожидалось 0 продавцов, но получено {len(response.sellers)}/"
                                            f"Телефон для поиска {+75541}, найденные продавцы = "
                                            f"{[s.id for s in response.sellers]}")
