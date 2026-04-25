import allure
import pytest

from tools import read_yaml


user_data = read_yaml("users_data.yaml")[0]


@allure.feature("Users模块")
@pytest.mark.users
class TestUsers:
    @allure.story("查询用户")
    @pytest.mark.smoke
    def test_get_all_users(self, users_api):
        response = users_api.get_all()
        assert response.status_code == 200
        assert len(response.json()) > 0

    @allure.story("查询用户")
    @pytest.mark.smoke
    def test_get_user_by_id(self, users_api):
        response = users_api.get_by_id(1)
        body = response.json()
        assert response.status_code == 200
        assert body["id"] == 1
        assert "userName" in body

    @allure.story("查询用户")
    def test_get_user_not_found(self, users_api):
        response = users_api.get_by_id(999999)
        assert response.status_code == 404

    @allure.story("新增用户")
    @pytest.mark.parametrize("data", user_data["create_users"])
    def test_create_user(self, users_api, data):
        response = users_api.create({"id": 0, **data})
        assert response.status_code == 200
        assert response.json()["userName"] == data["userName"]

    @allure.story("更新用户")
    def test_update_user(self, users_api):
        data = user_data["update_user"]
        response = users_api.update(1, {"id": 1, **data})
        assert response.status_code == 200
        assert response.json()["userName"] == data["userName"]

    @allure.story("删除用户")
    def test_delete_user(self, users_api):
        response = users_api.delete(1)
        assert response.status_code == 200

