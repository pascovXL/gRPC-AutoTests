import grpc
import allure

from client.grpc_out import seller_service_pb2_grpc
from client.grpc_out import seller_service_pb2
from helpers.interceptor import AllureLoggingInterceptor


class SellerClient:
    def __init__(self, channel: grpc.Channel):
        intercepted_channel = grpc.intercept_channel(channel, AllureLoggingInterceptor())
        self.stub = seller_service_pb2_grpc.SellerServiceStub(intercepted_channel)

    @allure.step("Создание продавца")
    def create_seller(self, user_data: dict):
        request = seller_service_pb2.SellerCreate(
            company_name=user_data["company_name"],
            phone=user_data["phone"],
            email=user_data["email"],
            account_number=str(user_data["account_number"]),
            inn=int(user_data["inn"]),
            bik=int(user_data["bik"])
        )
        return self.stub.CreateSeller(request)

    @allure.step("Получение продавца по ID")
    def get_seller(self, seller_id):
        request = seller_service_pb2.SellerID(seller_id=seller_id)
        return self.stub.GetSeller(request)

    @allure.step("Блокировка продавца")
    def block_seller(self, seller_id, is_blocked):
        request = seller_service_pb2.BlockSellerRequest(
            seller_id=seller_id,
            is_blocked=is_blocked
        )
        return self.stub.BlockSeller(request)

    @allure.step("Удаление продавца")
    def delete_seller(self, seller_id):
        request = seller_service_pb2.SellerID(seller_id=seller_id)
        return self.stub.DeleteSeller(request)

    @allure.step("Получение всех продавцов")
    def get_all_seller(self):
        request = seller_service_pb2.EmptyRequest()
        response = self.stub.GetAllSellers(request)
        return list(response)

    @allure.step("Получение продавцов по номеру телефона")
    def get_seller_by_phone(self, phone):
        request = seller_service_pb2.GetSellersByPhoneRequest(phone=phone)
        return self.stub.GetSellersByPhone(request)

    @allure.step("Получение финансовой информации продавца на дату")
    def seller_money_on_date(self, seller_id, on_date):
        request = seller_service_pb2.SellerMoneyOnDateRequest(
            seller_id=seller_id,
            on_date=on_date)
        return self.stub.SellerMoneyOnDate(request)
