import allure
from datetime import datetime, timedelta
from client.grpc_out.google.type import date_pb2


@allure.feature("Получение финансовой информации продавца на дату")
@allure.story("Получение финансовой информации продавца на 3 дня вперед")
@allure.tag("Positive")
def test_seller_money_on_future_date(grpc_client, create_seller):
    with allure.step("Создаем продавца и получаем его ID"):
        _, seller_id = create_seller

    with allure.step("Создаем дату для проверки на 3 дня вперед"):
        future_date = datetime.now() + timedelta(days=3)
        on_date = date_pb2.Date(
            year=future_date.year,
            month=future_date.month,
            day=future_date.day
        )

    with allure.step(f"Отправляем запрос на сервер на получение финансовой информации о продавце с "
                     f"ID: {seller_id} на 3 дня вперед"):
        response = grpc_client.seller_money_on_date(seller_id=seller_id, on_date=on_date)

    with allure.step("Проверяем что сервер вернул валидные поля"):
        assert response.orders_count.created >= 0, (f"Ожидалось что поле created существует и не отрицательное, "
                                                    f"фактический результат: {response.orders_count.created}")
        assert response.orders_count.sended >= 0, (f"Ожидалось что поле sended существует и не отрицательное, "
                                                   f"фактический результат: {response.orders_count.sended}")
        assert response.orders_count.delivered >= 0, (f"Ожидалось что поле delivered существует и не отрицательное, "
                                                      f"фактический результат: {response.orders_count.delivered}")
        assert response.delivered_amount.currency_code == "RUB", (
            f"Ожидалось что поле currency_code существует и вернет RUB, "
            f"фактический результат: {response.delivered_amount.currency_code}")
        assert response.delivered_amount.units >= 0, (f"Ожидалось что поле units существует и не отрицательное, "
                                                      f"фактический результат: {response.delivered_amount.units}")
        assert response.delivered_amount.nanos >= 0, (f"Ожидалось что поле nanos существует и не отрицательное, "
                                                      f"фактический результат: {response.delivered_amount.nanos}")


@allure.feature("Получение финансовой информации продавца на дату")
@allure.story("Получение финансовой информации продавца на 3 дня назад")
@allure.tag("Negative")
def test_seller_money_on_past_date(grpc_client, create_seller):
    with allure.step("Создаем продавца и получаем его ID"):
        _, seller_id = create_seller

    with allure.step("Создаем дату для проверки на 3 дня назад"):
        past_date = datetime.now() - timedelta(days=3)
        on_date = date_pb2.Date(
            year=past_date.year,
            month=past_date.month,
            day=past_date.day
        )

    with allure.step(f"Отправляем запрос на сервер на получение финансовой информации о продавце с "
                     f"ID: {seller_id} на 3 дня назад"):
        response = grpc_client.seller_money_on_date(seller_id=seller_id, on_date=on_date)

    with allure.step("Проверка что сервер возвращает пустые поля"):
        assert response.orders_count.created == 0, (f"Ожидалось что поле created пустое, "
                                                    f"фактический результат {response.orders_count.created}")
        assert response.orders_count.sended == 0, (f"Ожидалось что поле sended пустое, "
                                                   f"фактический результат {response.orders_count.sended}")
        assert response.orders_count.delivered == 0, (f"Ожидалось что поле delivered пустое, "
                                                      f"фактический результат {response.orders_count.delivered}")
        assert response.delivered_amount.units == 0, (f"Ожидалось что поле units пустое, "
                                                      f"фактический результат {response.delivered_amount.units}")
        assert response.delivered_amount.nanos == 0, (f"Ожидалось что поле nanos пустое, "
                                                      f"фактический результат {response.delivered_amount.nanos}")
