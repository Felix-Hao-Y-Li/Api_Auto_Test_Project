import allure
from base.base import BaseApi


class BooksApi(BaseApi):
    endpoint = "/api/v1/Books"

    @allure.step("获取全部图书")
    def get_all(self):
        return self.get()

    @allure.step("根据ID获取图书")
    def get_by_id(self, book_id: int):
        return self.get(f"/{book_id}")

    @allure.step("新增图书")
    def create(self, data: dict):
        return self.post(json=data)

    @allure.step("更新图书")
    def update(self, book_id: int, data: dict):
        return self.put(f"/{book_id}", json=data)

    @allure.step("删除图书")
    def delete(self, book_id: int):
        return self.request("delete", f"/{book_id}")
