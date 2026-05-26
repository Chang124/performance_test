import pytest
from client.api_client import query_alarm
from helpers.assertions import (
    print_response,
    assert_query_alarm_success,
)


@pytest.mark.impact
@pytest.mark.parametrize(
    "kwargs",
    [
        # only from - to
        dict(
            from_time="2025-06-06T00:00:00",
            to_time="2025-08-07T08:58:15",
        ),
        # with device
        dict(
            device="HNI-MX480-LAB",
            from_time="2025-06-06T00:00:00",
            to_time="2025-08-07T08:58:15",
        ),
        # with error entity
        dict(
            error_entity="LINE_CARD",
            from_time="2025-06-06T00:00:00",
            to_time="2025-08-07T08:58:15",
        ),
        # with device + error entity
        dict(
            device="HNI-MX480-LAB",
            error_entity="LINE_CARD",
            from_time="2025-06-06T00:00:00",
            to_time="2025-08-07T08:58:15",
        ),
    ],
)
def test_query_alarm_success_variants(impact_headers, kwargs):
    resp = query_alarm(headers=impact_headers, **kwargs)


    print_response("test_query_alarm_success_variants", resp)
    assert_query_alarm_success(resp)


# Missing auth
@pytest.mark.impact
@pytest.mark.negative
def test_query_alarm_missing_auth():
    resp = query_alarm(
        headers={},
        from_time="2025-08-06T00:00:00",
        to_time="2025-08-07T08:58:15",
    )


    print_response("test_query_alarm_missing_auth", resp)
    assert resp.status_code == 401


#  Mising from
@pytest.mark.impact
@pytest.mark.negative
def test_query_alarm_missing_from(impact_headers):
    resp = query_alarm(
        headers=impact_headers,
        from_time=None,
        to_time="2025-08-07T08:58:15",
    )


    print_response("test_query_alarm_missing_from", resp)
    assert resp.status_code == 400


# Missing to
@pytest.mark.impact
@pytest.mark.negative
def test_query_alarm_missing_to(impact_headers):
    resp = query_alarm(
        headers=impact_headers,
        from_time="2025-08-06T00:00:00",
        to_time=None,
    )


    print_response("test_query_alarm_missing_to", resp)
    assert resp.status_code == 400


# Swap from-to
@pytest.mark.impact
def test_query_alarm_swap_time_range(impact_headers):
    resp = query_alarm(
        headers=impact_headers,
        from_time="2025-08-07T00:00:00",
        to_time="2025-08-06T00:00:00",
    )


    print_response("test_query_alarm_swap_time_range", resp)
    assert resp.status_code == 200
    alarms = resp.json()["data"]["data"]["data"]
    assert alarms == []


# Eror entity không tồn tại
@pytest.mark.impact
def test_query_alarm_invalid_error_entity(impact_headers):
    resp = query_alarm(
        headers=impact_headers,
        error_entity="INVALID_ENTITY",
        from_time="2025-06-06T00:00:00",
        to_time="2025-08-07T08:58:15",
    )


    print_response("test_query_alarm_swap_time_range", resp)
    assert resp.status_code == 200


#  HTML report:
    # 3 cases: device, error entity, both
test_query_alarm_success_variants.description = (
    "from, to (bắt buộc); device, errorEntity (tùy chọn)"
)


test_query_alarm_success_variants.input_data = (
    "from_time=\"2025-06-06T00:00:00\", to_time=\"2025-08-07T08:58:15\""
)


test_query_alarm_success_variants.expected_outcome = (
    "API trả về HTTP 200. "
    "Danh sách alarm (nếu có) bao gồm đầy đủ thông tin impact "
    "và tổng số lần xảy ra lỗi."
)


    # Missing auth
test_query_alarm_missing_auth.description = (
    "Thiếu header Authorization"
)
test_query_alarm_missing_auth.input_data = (
    "headers={}"
)
test_query_alarm_missing_auth.expected_outcome = (
    "API trả về HTTP 401 (Unauthorized). "
)


    # Missing from
test_query_alarm_missing_from.description = (
    "Thiếu tham số from, chỉ truyền to"
)
test_query_alarm_missing_from.input_data = (
    "from_time=None, to_time=\"2025-08-07T08:58:15\""
)
test_query_alarm_missing_from.expected_outcome = (
    "API trả về HTTP 400 (Bad Request). "
    "Hệ thống từ chối xử lý do thiếu tham số bắt buộc."
)


    # Missing to
test_query_alarm_missing_to.description = (
    "Thiếu tham số to, chỉ truyền from"
)
test_query_alarm_missing_to.input_data = (
    "from_time=\"2025-08-06T00:00:00\", to_time=None"
)
test_query_alarm_missing_to.expected_outcome = (
    "API trả về HTTP 400 (Bad Request). "
)


    # Swap from-to
test_query_alarm_swap_time_range.description = (
    "Tham số from lớn hơn to (đảo ngược khoảng thời gian)"
)
test_query_alarm_swap_time_range.input_data = (
    "from_time=\"2025-08-07T00:00:00\", to_time=\"2025-08-06T00:00:00\""
)
test_query_alarm_swap_time_range.expected_outcome = (
    "API trả về HTTP 200. "
    "Danh sách alarm trả về rỗng do không có alarm nào trong khoảng thời gian này."
)


    # Eror entity không tồn tại
test_query_alarm_invalid_error_entity.description = (
    "Truyền errorEntity không tồn tại trong hệ thống"
)
test_query_alarm_invalid_error_entity.input_data = (
    "error_entity=\"INVALID_ENTITY\", "
    "from_time=\"2025-06-06T00:00:00\", to_time=\"2025-08-07T08:58:15\""
)
test_query_alarm_invalid_error_entity.expected_outcome = (
    "API trả về HTTP 200. "
    "Danh sách alarm trả về rỗng do không có alarm nào liên quan đến errorEntity này."
)


# pytest tests/api/test_api.py --html=reports/test_api.html --self-contained-html
