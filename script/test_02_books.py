import allure
import pytest

from tools import read_yaml


book_data = read_yaml("books_data.yaml")[0]


@allure.feature("Books模块")
@pytest.mark.books
class TestBooks:
    @allure.story("查询图书")
    @pytest.mark.smoke
    def test_get_all_books(self, books_api):
        response = books_api.get_all()
        assert response.status_code == 200
        assert len(response.json()) > 0

    @allure.story("查询图书")
    @pytest.mark.smoke
    def test_get_book_by_id(self, books_api):
        response = books_api.get_by_id(1)
        body = response.json()
        assert response.status_code == 200
        assert body["id"] == 1
        assert "title" in body
        assert "pageCount" in body

    @allure.story("查询图书")
    def test_get_book_not_found(self, books_api):
        response = books_api.get_by_id(999999)
        assert response.status_code == 404

    @allure.story("新增图书")
    @pytest.mark.parametrize("data", book_data["create_books"])
    def test_create_book(self, books_api, data):
        response = books_api.create({"id": 0, **data})
        body = response.json()
        assert response.status_code == 200
        assert body["title"] == data["title"]
        assert body["pageCount"] == data["pageCount"]

    @allure.story("更新图书")
    def test_update_book(self, books_api):
        data = book_data["update_book"]
        response = books_api.update(1, {"id": 1, **data})
        body = response.json()
        assert response.status_code == 200
        assert body["title"] == data["title"]
        assert body["pageCount"] == data["pageCount"]

    @allure.story("删除图书")
    def test_delete_book(self, books_api):
        response = books_api.delete(1)
        assert response.status_code == 200

