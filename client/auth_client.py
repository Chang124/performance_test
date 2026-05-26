import requests
from requests.auth import HTTPBasicAuth
from config.config import LOGIN_URL, BASIC_USERNAME, BASIC_PASSWORD


def request_token():


    return requests.post(
        LOGIN_URL,
        auth=HTTPBasicAuth(BASIC_USERNAME, BASIC_PASSWORD),
        verify=False
    )


def request_token_with_basic(username, password):
    return requests.post(
        LOGIN_URL,
        auth=HTTPBasicAuth(username, password),
        verify=False
    )
