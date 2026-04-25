# FakeRESTApi 接口自动化测试项目

基于 `pytest + requests + allure` 的接口自动化测试项目，目标接口为 [FakeRESTApi](https://fakerestapi.azurewebsites.net/index.html)。

## 项目结构

```text
├── config.py               # 项目路径、接口地址、超时时间
├── tools.py                # 读取测试数据、日志工具
├── conftest.py             # pytest fixtures
├── base/
│   └── base.py             # 接口请求基础封装
├── api/                    # 接口对象层，类似 Web 项目的 page 层
│   ├── activities_api.py
│   ├── books_api.py
│   └── users_api.py
├── data/                   # YAML 测试数据
│   ├── activities_data.yaml
│   ├── books_data.yaml
│   └── users_data.yaml
├── script/                 # 测试用例，类似 Web 项目的 script 层
│   ├── test_01_activities.py
│   ├── test_02_books.py
│   └── test_03_users.py
├── log/                    # 运行日志
├── report/                 # Allure 原始结果
├── allure-report/          # Allure HTML 报告
├── pytest.ini
├── requirements.txt
├── Jenkinsfile
└── run.py
```

## 快速开始

```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
pytest
```

运行指定范围：

```bash
pytest -m smoke
pytest -m books
pytest script/test_02_books.py
```

生成 Allure 报告：

```bash
python run.py

# 手动生成
pytest
allure generate report -o allure-report --clean
allure open allure-report
```

## 配置

默认接口地址为 `https://fakerestapi.azurewebsites.net`。需要切换环境时，用环境变量即可：

```bash
set API_BASE_URL=https://fakerestapi.azurewebsites.net
set API_TIMEOUT=10
```
