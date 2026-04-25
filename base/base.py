import json

import allure
import requests

from config import BASE_URL, TIMEOUT
from tools import log


class BaseApi:
    """Base class for API objects, similar to Web project's BasePage."""

    endpoint = ""
    session = requests.Session()

    def request(self, method, path="", **kwargs):
        url = self._url(path)
        kwargs.setdefault("timeout", TIMEOUT)

        with allure.step(f"{method.upper()} {url}"):
            self._log_request(method, url, kwargs)
            try:
                response = self.session.request(method, url, **kwargs)
            except requests.RequestException as exc:
                log.exception("请求异常: %s", exc)
                allure.attach(str(exc), name="请求异常", attachment_type=allure.attachment_type.TEXT)
                raise

            self._log_response(response)
            self._attach_allure(method, url, kwargs, response)
            return response

    def get(self, path="", **kwargs):
        return self.request("get", path, **kwargs)

    def post(self, path="", **kwargs):
        return self.request("post", path, **kwargs)

    def put(self, path="", **kwargs):
        return self.request("put", path, **kwargs)

    def delete(self, path="", **kwargs):
        return self.request("delete", path, **kwargs)

    def _url(self, path):
        if path.startswith(("http://", "https://")):
            return path
        endpoint = self.endpoint.rstrip("/")
        suffix = path if path.startswith("/") or not path else f"/{path}"
        return f"{BASE_URL}{endpoint}{suffix}"

    @staticmethod
    def _to_text(value):
        return json.dumps(value, ensure_ascii=False, indent=2, default=str)

    def _log_request(self, method, url, kwargs):
        log.info("%s %s", method.upper(), url)
        if kwargs.get("params"):
            log.info("请求参数: %s", kwargs["params"])
        if kwargs.get("json"):
            log.info("请求体: %s", self._to_text(kwargs["json"]))

    def _log_response(self, response):
        log.info("响应状态码: %s", response.status_code)

    def _attach_allure(self, method, url, kwargs, response):
        request_info = {
            "method": method.upper(),
            "url": url,
            "params": kwargs.get("params", {}),
            "json": kwargs.get("json", {}),
        }
        allure.attach(self._to_text(request_info), "请求信息", allure.attachment_type.JSON)

        try:
            body = self._to_text(response.json())
            attachment_type = allure.attachment_type.JSON
        except ValueError:
            body = response.text
            attachment_type = allure.attachment_type.TEXT

        allure.attach(body, "响应信息", attachment_type)

