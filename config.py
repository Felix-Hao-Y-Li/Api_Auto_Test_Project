import os


PATH = os.path.dirname(os.path.abspath(__file__))

# FakeRESTApi service address. Override it with API_BASE_URL when needed.
BASE_URL = os.getenv("API_BASE_URL", "https://fakerestapi.azurewebsites.net").rstrip("/")
TIMEOUT = int(os.getenv("API_TIMEOUT", "10"))

