import pytest
import faker
import grpc
from client.seller_client import SellerClient


def pytest_addoption(parser):
    parser.addoption("--api_url", default="193.108.113.4:82")


@pytest.fixture(scope="session")
def grpc_channel(request):
    api_url = request.config.getoption("--api_url")
    channel = grpc.insecure_channel(api_url)
    yield channel
    channel.close()


@pytest.fixture(scope="session")
def grpc_client(grpc_channel):
    return SellerClient(grpc_channel)


@pytest.fixture()
def user_data():
    fake = faker.Faker()
    return {
        "account_number": fake.random_int(min=10 ** 19, max=10 ** 20 - 1),
        "bik": fake.random_int(min=10 ** 8, max=10 ** 9 - 1),
        "company_name": fake.name(),
        "email": fake.email(),
        "inn": fake.random_int(min=10 ** 9, max=10 ** 10 - 1),
        "phone": fake.numerify(text=f'+7{10 * "#"}'),
    }


@pytest.fixture
def create_seller(grpc_client, user_data):
    response = grpc_client.create_seller(user_data)
    seller_id = response.seller_id
    if seller_id == 0:
        raise ValueError(f"invalid id: {seller_id}")

    return user_data, seller_id
