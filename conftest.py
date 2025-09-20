import pytest


def pytest_addoption(parser):
    parser.addoption("--api_url", default="193.108.113.4:82")


@pytest.fixture(scope="session")
def grpc_client(request):
    pass
