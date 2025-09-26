import allure
from datetime import datetime, timedelta
from client.grpc_out.google.type import date_pb2


@allure.feature("Получение финансовой информации продавца на дату")
@allure.story("Получение финансовой информации продавца на 3 дня вперед")
@allure.tag("Positive")
def test_seller_money_on_future_date(grpc_client, create_seller):
    _, seller_id = create_seller
    future_date = datetime.now() + timedelta(days=3)
    on_date = date_pb2.Date(
        year=future_date.year,
        month=future_date.month,
        day=future_date.day
    )

    response = grpc_client.seller_money_on_date(seller_id=seller_id, on_date=on_date)
    with allure.step("Проверяем что сервер вернул валидные поля"):
        assert response.orders_count.created >= 0
        assert response.orders_count.sended >= 0
        assert response.orders_count.delivered >= 0
        assert response.delivered_amount.currency_code == "RUB"
        assert response.delivered_amount.units >= 0
        assert response.delivered_amount.nanos >= 0


@allure.feature("Получение финансовой информации продавца на дату")
@allure.story("Получение финансовой информации продавца на 3 дня назад")
@allure.tag("Negative")
def test_seller_money_on_past_date(grpc_client, create_seller):
    _, seller_id = create_seller
    past_date = datetime.now() - timedelta(days=3)
    on_date = date_pb2.Date(
        year=past_date.year,
        month=past_date.month,
        day=past_date.day
    )

    response = grpc_client.seller_money_on_date(seller_id=seller_id, on_date=on_date)

    with allure.step("Проверка что сервер возвращает пустые поля"):
        assert response.orders_count.created == 0
        assert response.orders_count.sended == 0
        assert response.orders_count.delivered == 0
        assert response.delivered_amount.units == 0
        assert response.delivered_amount.nanos == 0
