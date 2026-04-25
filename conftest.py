import pytest

from api.activities_api import ActivitiesApi
from api.books_api import BooksApi
from api.users_api import UsersApi


@pytest.fixture(scope="session")
def activities_api():
    return ActivitiesApi()


@pytest.fixture(scope="session")
def books_api():
    return BooksApi()


@pytest.fixture(scope="session")
def users_api():
    return UsersApi()

