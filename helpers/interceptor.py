import grpc
import allure
from google.protobuf.json_format import MessageToJson


class AllureLoggingInterceptor(grpc.UnaryUnaryClientInterceptor):

    def intercept_unary_unary(self, continuation, client_call_details, request):
        method_name = client_call_details.method.split('/')[-1]
        allure.attach(
            MessageToJson(request),
            name=f"gRPC Request: {method_name}",
            attachment_type=allure.attachment_type.JSON
        )

        response = continuation(client_call_details, request)

        if not response.exception():
            allure.attach(
                MessageToJson(response.result()),
                name=f"gRPC Response: {method_name}",
                attachment_type=allure.attachment_type.JSON
            )
        else:
            error = response.exception()
            allure.attach(
                f"Error: {error.code()}\nDetails: {error.details()}",
                name=f"gRPC Error: {method_name}",
                attachment_type=allure.attachment_type.TEXT
            )

        return response
