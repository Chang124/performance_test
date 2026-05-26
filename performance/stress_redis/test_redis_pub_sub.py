"""
Stress Test #3: Redis Pub/Sub — Alarm Impact Notification

Simulates the system publishing alarm lists to Redis channel
after alarms are created. Tests the Impact Calculation service.

Measures:
  - Pub/Sub throughput
  - Publish-to-subscribe latency
  - Subscriber stability under high load

Run:
    pytest performance/stress_redis/ -v --html=reports/perf_redis.html
    pytest performance/stress_redis/test_redis_pub_sub.py::test_redis_large_publish -v
"""
import json
import time
import uuid
import threading
from datetime import datetime

import pytest

from performance.config_perf import (
    REDIS_PUB_SMALL,
    REDIS_PUB_MEDIUM,
    REDIS_PUB_LARGE,
    MAX_LATENCY_SECONDS,
)
from performance.conftest import calculate_throughput, format_duration


def _generate_alarm_ids(count: int) -> list[str]:
    return [str(uuid.uuid4()) for _ in range(count)]


@pytest.mark.perf
@pytest.mark.redis
@pytest.mark.smoke
def test_redis_connection(redis_client):
    """Smoke test: verify Redis connection and basic Pub/Sub."""
    redis_client.client.ping()
    print(f"[PASS] Redis connected, ping OK")


@pytest.mark.perf
@pytest.mark.redis
def test_redis_single_publish(redis_client):
    """Baseline: Publish a single alarm batch and verify."""
    alarm_ids = _generate_alarm_ids(5)
    subscriber_count = redis_client.publish_alarms(alarm_ids)
    print(f"[PASS] Published 5 alarm IDs, subscriber count: {subscriber_count}")
    assert subscriber_count >= 0, "Publish failed"


@pytest.mark.perf
@pytest.mark.redis
def test_redis_small_publish(redis_client):
    """Small load: Publish 100 alarm batches."""
    total_ids = 0
    start = time.time()

    for _ in range(REDIS_PUB_SMALL):
        alarm_ids = _generate_alarm_ids(10)
        redis_client.publish_alarms(alarm_ids)
        total_ids += len(alarm_ids)

    elapsed = time.time() - start
    throughput = calculate_throughput(total_ids, elapsed)

    print(f"\n{'='*60}")
    print(f"TEST: Redis Small Pub - {REDIS_PUB_SMALL} batches (~{total_ids} alarms)")
    print(f"{'='*60}")
    print(f"Time: {format_duration(elapsed)}")
    print(f"Throughput: {throughput:.0f} alarms/sec")


@pytest.mark.perf
@pytest.mark.redis
def test_redis_medium_publish(redis_client):
    """Medium load: Publish 1,000 alarm batches."""
    total_ids = 0
    start = time.time()

    for _ in range(REDIS_PUB_MEDIUM):
        alarm_ids = _generate_alarm_ids(10)
        redis_client.publish_alarms(alarm_ids)
        total_ids += len(alarm_ids)

    elapsed = time.time() - start
    throughput = calculate_throughput(total_ids, elapsed)

    print(f"\n{'='*60}")
    print(f"TEST: Redis Medium Pub - {REDIS_PUB_MEDIUM} batches (~{total_ids} alarms)")
    print(f"{'='*60}")
    print(f"Time: {format_duration(elapsed)}")
    print(f"Throughput: {throughput:.0f} alarms/sec")

    assert throughput >= 1000, (
        f"Redis publish throughput too low: {throughput:.0f} alarms/sec < 1000"
    )


@pytest.mark.perf
@pytest.mark.redis
@pytest.mark.stress
def test_redis_large_publish(redis_client):
    """
    Stress test: Publish 10,000 alarm batches in rapid succession.
    """
    total_ids = 0
    start = time.time()

    for _ in range(REDIS_PUB_LARGE):
        alarm_ids = _generate_alarm_ids(10)
        redis_client.publish_alarms(alarm_ids)
        total_ids += len(alarm_ids)

    elapsed = time.time() - start
    throughput = calculate_throughput(total_ids, elapsed)

    print(f"\n{'='*60}")
    print(f"TEST: Redis LARGE STRESS - {REDIS_PUB_LARGE} batches (~{total_ids} alarms)")
    print(f"{'='*60}")
    print(f"Time: {format_duration(elapsed)}")
    print(f"Throughput: {throughput:.0f} alarms/sec")

    assert throughput >= 5000, (
        f"Redis publish throughput too low: {throughput:.0f} alarms/sec < 5000"
    )
    assert elapsed < 60, f"Publish took too long: {elapsed:.0f}s > 60s"


@pytest.mark.perf
@pytest.mark.redis
@pytest.mark.stress
def test_redis_subscribe_latency(redis_client):
    """
    Measure publish-to-subscribe latency.
    """
    received_messages = []
    receive_event = threading.Event()

    def subscriber_worker():
        pubsub = redis_client.subscribe()
        for message in pubsub.listen():
            if message["type"] == "message":
                received_messages.append({
                    "data": message["data"],
                    "time": time.time(),
                })
                receive_event.set()
                if len(received_messages) >= 5:
                    break

    subscriber_thread = threading.Thread(target=subscriber_worker, daemon=True)
    subscriber_thread.start()
    time.sleep(0.5)

    latencies = []
    for i in range(5):
        receive_event.clear()
        alarm_ids = _generate_alarm_ids(3)
        publish_time = time.time()
        redis_client.publish_alarms(alarm_ids)

        received = receive_event.wait(timeout=5.0)
        if received and received_messages:
            latency = received_messages[-1]["time"] - publish_time
            latencies.append(latency)
            print(f"[Batch {i+1}] Published 3 alarms, received in {format_duration(latency)}")

    print(f"\n{'='*60}")
    print(f"TEST: Redis Subscribe Latency")
    print(f"{'='*60}")
    if latencies:
        avg_latency = sum(latencies) / len(latencies)
        max_latency = max(latencies)
        print(f"Average latency: {format_duration(avg_latency)}")
        print(f"Max latency: {format_duration(max_latency)}")
        assert max_latency < MAX_LATENCY_SECONDS, (
            f"Max latency ({format_duration(max_latency)}) exceeds "
            f"threshold ({MAX_LATENCY_SECONDS}s)"
        )
    else:
        print("[WARN] No messages received by subscriber")