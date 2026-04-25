import allure
from base.base import BaseApi


class UsersApi(BaseApi):
    endpoint = "/api/v1/Users"

    @allure.step("获取全部用户")
    def get_all(self):
        return self.get()

    @allure.step("根据ID获取用户")
    def get_by_id(self, user_id: int):
        return self.get(f"/{user_id}")

    @allure.step("新增用户")
    def create(self, data: dict):
        return self.post(json=data)

    @allure.step("更新用户")
    def update(self, user_id: int, data: dict):
        return self.put(f"/{user_id}", json=data)

    @allure.step("删除用户")
    def delete(self, user_id: int):
        return self.request("delete", f"/{user_id}")
