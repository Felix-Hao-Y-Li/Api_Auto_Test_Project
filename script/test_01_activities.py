import allure
import pytest

from tools import read_yaml


activity_data = read_yaml("activities_data.yaml")[0]


@allure.feature("Activities模块")
@pytest.mark.activities
class TestActivities:
    @allure.story("查询活动")
    @pytest.mark.smoke
    def test_get_all_activities(self, activities_api):
        response = activities_api.get_all()
        assert response.status_code == 200
        assert len(response.json()) > 0

    @allure.story("查询活动")
    @pytest.mark.smoke
    def test_get_activity_by_id(self, activities_api):
        response = activities_api.get_by_id(1)
        body = response.json()
        assert response.status_code == 200
        assert body["id"] == 1
        assert "title" in body

    @allure.story("查询活动")
    def test_get_activity_not_found(self, activities_api):
        response = activities_api.get_by_id(999999)
        assert response.status_code == 404

    @allure.story("新增活动")
    @pytest.mark.parametrize("data", activity_data["create_activities"])
    def test_create_activity(self, activities_api, data):
        response = activities_api.create({"id": 0, **data})
        body = response.json()
        assert response.status_code == 200
        assert body["title"] == data["title"]
        assert body["completed"] == data["completed"]

    @allure.story("更新活动")
    def test_update_activity(self, activities_api):
        data = activity_data["update_activity"]
        response = activities_api.update(1, {"id": 1, **data})
        assert response.status_code == 200
        assert response.json()["title"] == data["title"]

    @allure.story("删除活动")
    def test_delete_activity(self, activities_api):
        response = activities_api.delete(1)
        assert response.status_code == 200

