"""
Stress Test #2a: ELK → Processing DATA — Bulk Insert Logs

Simulates devices sending logs into Elasticsearch.
Measures:
  - Bulk insert throughput (logs/sec)
  - ES index performance
  - Memory usage during bulk writes

Run:
    pytest performance/stress_elk_processing/test_bulk_insert_logs.py -v
    pytest performance/stress_elk_processing/ -v --html=reports/perf_elk.html
"""
import json
import time
import uuid
from datetime import datetime

import pytest
from elasticsearch import Elasticsearch, helpers

from config.config import get_elk_url
from performance.config_perf import (
    ELK_BULK_SMALL,
    ELK_BULK_MEDIUM,
    ELK_BULK_LARGE,
    ELK_LOG_SIZE_BYTES,
)
from performance.conftest import calculate_throughput, format_duration


def _generate_syslog_log(index_name: str, log_id: int, size_bytes: int = 1024) -> dict:
    """Generate a realistic syslog entry for stress testing."""
    device_ips = [
        "172.27.163.230", "172.27.163.231", "172.27.163.232",
        "172.27.216.145", "118.70.0.125", "118.70.0.137",
    ]
    severities = ["CRITICAL", "MAJOR", "WARNING", "MINOR", "INFO", "NOTICE"]
    messages = [
        "XMCHIP:MALLOC: DREF MEMORY PARITY ERROR on fpc4",
        "LINK DOWN: Interface xe-1/0/1 is down",
        "SNMP: High CPU usage on FPC 2",
        "BGP: Neighbor 10.0.0.1 state changed to DOWN",
        "OSPF: Adjacency Lost with 192.168.1.1",
    ]

    payload = {
        "@timestamp": datetime.utcnow().isoformat() + "Z",
        "host": device_ips[log_id % len(device_ips)],
        "severity": severities[log_id % len(severities)],
        "facility": "local0",
        "message": messages[log_id % len(messages)],
        "process": "junos-kernel",
        "pid": 1000 + (log_id % 100),
        "device_ip": device_ips[log_id % len(device_ips)],
        "device_name": f"MX480-LAB-{(log_id % 5) + 1}",
        "error_entity": f"FPC{log_id % 8}",
        "fingerprint": f"FPC{log_id % 8}|{device_ips[log_id % len(device_ips)]}",
    }

    current_size = len(json.dumps(payload))
    if current_size < size_bytes:
        payload["_padding"] = "x" * (size_bytes - current_size)

    return {
        "_index": index_name,
        "_id": str(uuid.uuid4()),
        "_source": payload,
    }


def _generate_bulk_actions(index_name: str, count: int, size_bytes: int):
    for i in range(count):
        yield _generate_syslog_log(index_name, i, size_bytes)


@pytest.mark.perf
@pytest.mark.elk
@pytest.mark.smoke
def test_elk_connection():
    """Smoke test: verify Elasticsearch is reachable."""
    es = Elasticsearch(get_elk_url())
    assert es.ping(), "Cannot connect to Elasticsearch"
    info = es.info()
    print(f"[PASS] Elasticsearch connected: {info.get('version', {}).get('number', 'unknown')}")


@pytest.mark.perf
@pytest.mark.elk
def test_elk_bulk_small(elk_index_name):
    """Baseline: Insert 10,000 logs into ES."""
    es = Elasticsearch(get_elk_url())
    actions = list(_generate_bulk_actions(elk_index_name, ELK_BULK_SMALL, ELK_LOG_SIZE_BYTES))

    start = time.time()
    success, errors = helpers.bulk(es, actions, raise_on_error=False)
    elapsed = time.time() - start

    throughput = calculate_throughput(success, elapsed)

    print(f"\n{'='*60}")
    print(f"TEST: ELK Bulk Small - {ELK_BULK_SMALL} logs @ ~{ELK_LOG_SIZE_BYTES}B each")
    print(f"{'='*60}")
    print(f"Inserted: {success} docs")
    print(f"Errors: {errors}")
    print(f"Time: {format_duration(elapsed)}")
    print(f"Throughput: {throughput:.0f} docs/sec")

    assert errors == 0, f"Bulk insert had {errors} errors"
    assert success == ELK_BULK_SMALL, f"Expected {ELK_BULK_SMALL} inserts, got {success}"


@pytest.mark.perf
@pytest.mark.elk
def test_elk_bulk_medium(elk_index_name):
    """Medium load: Insert 100,000 logs into ES."""
    es = Elasticsearch(get_elk_url())
    actions = list(_generate_bulk_actions(elk_index_name, ELK_BULK_MEDIUM, ELK_LOG_SIZE_BYTES))

    start = time.time()
    success, errors = helpers.bulk(es, actions, chunk_size=5000, raise_on_error=False)
    elapsed = time.time() - start

    throughput = calculate_throughput(success, elapsed)

    print(f"\n{'='*60}")
    print(f"TEST: ELK Bulk Medium - {ELK_BULK_MEDIUM} logs")
    print(f"{'='*60}")
    print(f"Inserted: {success} docs")
    print(f"Errors: {errors}")
    print(f"Time: {format_duration(elapsed)}")
    print(f"Throughput: {throughput:.0f} docs/sec")

    assert errors == 0
    assert success == ELK_BULK_MEDIUM
    assert throughput >= 1000, (
        f"ES insert throughput too low: {throughput:.0f} docs/sec < 1000"
    )


@pytest.mark.perf
@pytest.mark.elk
@pytest.mark.stress
def test_elk_bulk_large(elk_index_name):
    """
    Stress test: Insert 1,000,000 logs into ES.
    """
    es = Elasticsearch(get_elk_url())
    actions = _generate_bulk_actions(elk_index_name, ELK_BULK_LARGE, ELK_LOG_SIZE_BYTES)

    start = time.time()
    success, errors = helpers.bulk(es, actions, chunk_size=10000, raise_on_error=False)
    elapsed = time.time() - start

    throughput = calculate_throughput(success, elapsed)

    print(f"\n{'='*60}")
    print(f"TEST: ELK Bulk LARGE STRESS - {ELK_BULK_LARGE} logs")
    print(f"{'='*60}")
    print(f"Inserted: {success} docs")
    print(f"Errors: {errors}")
    print(f"Time: {format_duration(elapsed)}")
    print(f"Throughput: {throughput:.0f} docs/sec")

    assert errors == 0
    assert elapsed < 300, f"Bulk insert took too long: {elapsed:.0f}s > 300s"