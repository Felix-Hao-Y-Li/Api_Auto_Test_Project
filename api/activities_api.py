import allure
from base.base import BaseApi


class ActivitiesApi(BaseApi):
    endpoint = "/api/v1/Activities"

    @allure.step("获取全部活动")
    def get_all(self):
        return self.get()

    @allure.step("根据ID获取活动")
    def get_by_id(self, activity_id: int):
        return self.get(f"/{activity_id}")

    @allure.step("新增活动")
    def create(self, data: dict):
        return self.post(json=data)

    @allure.step("更新活动")
    def update(self, activity_id: int, data: dict):
        return self.put(f"/{activity_id}", json=data)

    @allure.step("删除活动")
    def delete(self, activity_id: int):
        return self.request("delete", f"/{activity_id}")
