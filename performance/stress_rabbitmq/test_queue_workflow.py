"""
Stress Test #1: RabbitMQ Queue 'current_alarms_handle'

Simulates the Producer pushing messages into the queue.
Measures:
  - Queue depth growth
  - Publish throughput
  - Latency simulation
  - Consumer backpressure behavior

Run:
    pytest performance/stress_rabbitmq/ -v --html=reports/perf_rabbitmq.html
    pytest performance/stress_rabbitmq/test_queue_workflow.py::test_queue_burst -v
"""
import time
import uuid
import pytest
from performance.config_perf import (
    RABBITMQ_SMALL_COUNT, RABBITMQ_SMALL_INTERVAL_MS,
    RABBITMQ_MEDIUM_COUNT, RABBITMQ_MEDIUM_INTERVAL_MS,
    RABBITMQ_LARGE_COUNT, RABBITMQ_LARGE_INTERVAL_MS,
    RABBITMQ_BURST_COUNT, RABBITMQ_BURST_INTERVAL_MS,
    RABBITMQ_MAX_DEPTH_THRESHOLD,
    WORKFLOW_IDS,
    MAX_LATENCY_SECONDS,
    MIN_THROUGHPUT_MSGS_PER_SEC,
)
from performance.conftest import calculate_throughput, format_duration


def _generate_messages(count: int) -> list[tuple[str, str]]:
    """Generate (alarm_id, workflow_id) tuples for testing."""
    messages = []
    for i in range(count):
        alarm_id = str(uuid.uuid4())
        workflow_id = WORKFLOW_IDS[i % len(WORKFLOW_IDS)]
        messages.append((alarm_id, workflow_id))
    return messages


@pytest.mark.perf
@pytest.mark.rabbitmq
@pytest.mark.smoke
def test_queue_connect(rabbitmq_client):
    """Smoke test: verify RabbitMQ connection and basic publish."""
    messages = _generate_messages(5)
    start = time.time()
    for alarm_id, workflow_id in messages:
        rabbitmq_client.publish_message(alarm_id, workflow_id)
    elapsed = time.time() - start

    depth = rabbitmq_client.get_queue_depth()
    assert depth >= 5, f"Expected at least 5 messages in queue, got {depth}"
    print(f"[PASS] Published 5 messages in {format_duration(elapsed)}")
    print(f"[PASS] Queue depth after publish: {depth}")


@pytest.mark.perf
@pytest.mark.rabbitmq
def test_queue_small(rabbitmq_client, clean_queue):
    """Baseline: 100 messages at 100ms interval."""
    messages = _generate_messages(RABBITMQ_SMALL_COUNT)
    start = time.time()
    rabbitmq_client.publish_batch(messages, interval_ms=RABBITMQ_SMALL_INTERVAL_MS)
    elapsed = time.time() - start

    throughput = calculate_throughput(len(messages), elapsed)
    depth = rabbitmq_client.get_queue_depth()

    print(f"\n{'='*60}")
    print(f"TEST: Small Load - {RABBITMQ_SMALL_COUNT} messages @ {RABBITMQ_SMALL_INTERVAL_MS}ms")
    print(f"{'='*60}")
    print(f"Total time: {format_duration(elapsed)}")
    print(f"Throughput: {throughput:.1f} msgs/sec")
    print(f"Queue depth: {depth}")

    assert throughput >= MIN_THROUGHPUT_MSGS_PER_SEC, (
        f"Throughput too low: {throughput:.1f} < {MIN_THROUGHPUT_MSGS_PER_SEC}"
    )


@pytest.mark.perf
@pytest.mark.rabbitmq
def test_queue_medium(rabbitmq_client, clean_queue):
    """Medium load: 1,000 messages at 50ms interval."""
    messages = _generate_messages(RABBITMQ_MEDIUM_COUNT)
    start = time.time()
    rabbitmq_client.publish_batch(messages, interval_ms=RABBITMQ_MEDIUM_INTERVAL_MS)
    elapsed = time.time() - start

    throughput = calculate_throughput(len(messages), elapsed)
    depth = rabbitmq_client.get_queue_depth()

    print(f"\n{'='*60}")
    print(f"TEST: Medium Load - {RABBITMQ_MEDIUM_COUNT} messages @ {RABBITMQ_MEDIUM_INTERVAL_MS}ms")
    print(f"{'='*60}")
    print(f"Total time: {format_duration(elapsed)}")
    print(f"Throughput: {throughput:.1f} msgs/sec")
    print(f"Queue depth: {depth}")

    assert throughput >= MIN_THROUGHPUT_MSGS_PER_SEC


@pytest.mark.perf
@pytest.mark.rabbitmq
def test_queue_large(rabbitmq_client, clean_queue):
    """High load: 10,000 messages at 10ms interval."""
    messages = _generate_messages(RABBITMQ_LARGE_COUNT)
    start = time.time()
    rabbitmq_client.publish_batch(messages, interval_ms=RABBITMQ_LARGE_INTERVAL_MS)
    elapsed = time.time() - start

    throughput = calculate_throughput(len(messages), elapsed)
    depth = rabbitmq_client.get_queue_depth()

    print(f"\n{'='*60}")
    print(f"TEST: Large Load - {RABBITMQ_LARGE_COUNT} messages @ {RABBITMQ_LARGE_INTERVAL_MS}ms")
    print(f"{'='*60}")
    print(f"Total time: {format_duration(elapsed)}")
    print(f"Throughput: {throughput:.1f} msgs/sec")
    print(f"Queue depth: {depth}")

    assert throughput >= MIN_THROUGHPUT_MSGS_PER_SEC
    if depth > RABBITMQ_MAX_DEPTH_THRESHOLD:
        print(f"[WARN] Queue depth ({depth}) exceeds threshold ({RABBITMQ_MAX_DEPTH_THRESHOLD})")
        print("[WARN] Workers may be falling behind — check consumer throughput")


@pytest.mark.perf
@pytest.mark.rabbitmq
@pytest.mark.stress
def test_queue_burst(rabbitmq_client, clean_queue):
    """
    Burst stress test: 50,000 messages at once (no delay).
    """
    messages = _generate_messages(RABBITMQ_BURST_COUNT)
    start = time.time()
    rabbitmq_client.publish_batch(messages, interval_ms=RABBITMQ_BURST_INTERVAL_MS)
    elapsed = time.time() - start

    throughput = calculate_throughput(len(messages), elapsed)
    depth = rabbitmq_client.get_queue_depth()

    print(f"\n{'='*60}")
    print(f"TEST: BURST STRESS - {RABBITMQ_BURST_COUNT} messages BURST")
    print(f"{'='*60}")
    print(f"Total time: {format_duration(elapsed)}")
    print(f"Throughput: {throughput:.1f} msgs/sec")
    print(f"Queue depth after burst: {depth}")

    assert throughput >= 500, (
        f"Burst throughput too low: {throughput:.1f} msgs/sec"
    )
    assert elapsed < 60, (
        f"Burst took too long: {elapsed:.1f}s > 60s"
    )