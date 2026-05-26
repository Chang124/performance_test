"""
Root conftest.py for all pytest tests.
Provides shared fixtures: MongoDB connection, ES client, auth headers.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
import pytest_html
from py.xml import html

# MongoDB
from mongoengine import connect, disconnect
from config.config import DB_NAME
from database.mongo_client import get_mongo_uri

# Elasticsearch
from elasticsearch import Elasticsearch
from config.config import get_elk_url


# ===========================
# pytest-html report hooks
# ===========================
def pytest_configure(config):
    config._metadata = {}  # reset metadata


def pytest_html_report_title(report):
    report.title = "Test Report - Hệ thống tự động xử lý sự cố"


def pytest_html_results_summary(prefix, summary, postfix):
    prefix.extend([
        "Project: XLSC Automated Testing",
        "Tester: Nguyen Quynh Trang",
    ])


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call":
        for attr in ["description", "input_data", "expected_outcome"]:
            val = getattr(item, attr, "")
            setattr(report, attr, val)


@pytest.mark.optionalhook
def pytest_html_results_table_header(cells):
    cells.insert(1, html.th("Description"))
    cells.insert(2, html.th("Input"))
    cells.insert(3, html.th("Module"))
    cells.insert(4, html.th("Expected Outcome"))


@pytest.mark.optionalhook
def pytest_html_results_table_row(report, cells):
    test_file = os.path.basename(report.nodeid.split("::")[0])
    cells.insert(1, html.td(getattr(report, "description", "")))
    cells.insert(2, html.td(getattr(report, "input_data", "")))
    cells.insert(3, html.td(test_file))
    cells.insert(4, html.td(getattr(report, "expected_outcome", "")))


# ===========================
# Shared fixtures
# ===========================
@pytest.fixture(scope="session", autouse=True)
def mongo_client():
    """Kết nối MongoDB trước khi chạy test và disconnect sau khi xong"""
    connect(db=DB_NAME, host=get_mongo_uri())
    print(f"[Mongo] Connected to {DB_NAME}")
    yield
    disconnect()
    print("[Mongo] Disconnected")


@pytest.fixture(scope="session")
def es_client():
    """Tạo Elasticsearch client từ config"""
    es = Elasticsearch(get_elk_url())
    if not es.ping():
        raise RuntimeError("[ELK] Cannot connect to Elasticsearch")
    print("[ELK] Connected to Elasticsearch")
    return es


from client.auth_client import request_token


@pytest.fixture(scope="function")
def auth_headers():
    """Get auth headers for API tests."""
    resp = request_token()
    assert resp.status_code == 200
    body = resp.json()
    assert "data" in body
    assert "token" in body["data"]
    token = body["data"]["token"]
    return {
        "Authorization": f"Bearer {token}",
        "x-access-token": token,
    }


@pytest.fixture(scope="session")
def impact_headers():
    """Get impact-specific auth headers."""
    resp = request_token()
    assert resp.status_code == 200
    token = resp.json()["data"]["token"]
    return {"x-access-token": token}