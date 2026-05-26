import pytest
import requests
from client.auth_client import request_token, request_token_with_basic
from config.config import LOGIN_URL


# Case 1: Lấy token thành công
@pytest.mark.auth
@pytest.mark.smoke
def test_get_token_success():
    resp = request_token()
    assert resp.status_code == 200


    body = resp.json()


    # Assert wrapper
    assert "data" in body
    assert isinstance(body["data"], dict)


    # Assert token
    assert "token" in body["data"]
    assert isinstance(body["data"]["token"], str)
    assert body["data"]["token"] != ""


# Case 2: Sai username / password
@pytest.mark.auth
@pytest.mark.negative
def test_get_token_invalid_basic_auth():
    resp = request_token_with_basic("wrong-user", "wrong-pass")
    assert resp.status_code == 401




# # Case 3: Thiếu header Authorization
@pytest.mark.auth
@pytest.mark.negative
def test_get_token_missing_auth_header():
    resp = requests.post(LOGIN_URL, verify=False)
    assert resp.status_code == 401


# pytest tests/auth/test_auth.py


# pytest tests/auth/test_auth.py --html=reports/test_auth.html --self-contained-html
