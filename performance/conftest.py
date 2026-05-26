"""
Shared fixtures for all performance/stress tests.
"""
import os
import sys
import time
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database.rabbitmq_client import RabbitMQClient
from database.redis_client import RedisPubSubClient
from database.mongo_client import get_mongo_uri
from database.elasticsearch_client import get_elk_url


@pytest.fixture(scope="session")
def rabbitmq_client():
    """Shared RabbitMQ connection for all queue tests."""
    client = RabbitMQClient()
    try:
        client.connect()
        yield client
    finally:
        client.disconnect()


@pytest.fixture(scope="session")
def redis_client():
    """Shared Redis connection for all Pub/Sub tests."""
    client = RedisPubSubClient()
    try:
        client.connect()
        yield client
    finally:
        client.disconnect()


@pytest.fixture(scope="function")
def elk_index_name():
    """Generate a unique ES index name for isolation (cleanup-friendly)."""
    ts = int(time.time() * 1000)
    index = f"perf-test-{ts}"
    yield index
    from elasticsearch import Elasticsearch
    es = Elasticsearch(get_elk_url())
    if es.indices.exists(index=index):
        es.indices.delete(index=index)
        print(f"[Cleanup] Deleted ES index: {index}")


@pytest.fixture(scope="function")
def clean_queue(rabbitmq_client):
    """Ensure queue is empty before and after test."""
    rabbitmq_client.purge_queue()
    yield
    rabbitmq_client.purge_queue()


def format_duration(seconds: float) -> str:
    """Format duration for human-readable output."""
    if seconds < 1:
        return f"{seconds * 1000:.1f}ms"
    return f"{seconds:.2f}s"


def calculate_throughput(total_items: int, elapsed_seconds: float) -> float:
    """Calculate throughput in items/second."""
    if elapsed_seconds <= 0:
        return 0.0
    return total_items / elapsed_seconds