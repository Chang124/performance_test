"""
Stress Test #2b: ELK → Processing DATA — Job Query + Alarm Creation

Simulates the processing job that:
  1. Queries ELK for recent logs
  2. Creates/saves alarm records in MongoDB

Measures:
  - Query latency on ES with large datasets
  - MongoDB insert throughput for alarms
  - End-to-end processing time

Run:
    pytest performance/stress_elk_processing/test_job_query_alarms.py -v
"""
import time
from datetime import datetime, timedelta
from bson import ObjectId
import pytest
from elasticsearch import Elasticsearch

from config.config import get_elk_url, DB_NAME
from database.mongo_client import get_mongo_uri
from models.current_alarm import CurrentAlarm, create_error_detail
from performance.conftest import calculate_throughput, format_duration
from performance.config_perf import (
    MONGO_BULK_ALARM_COUNT,
)


@pytest.mark.perf
@pytest.mark.mongo
@pytest.mark.smoke
def test_mongo_connection():
    """Smoke test: verify MongoDB is reachable."""
    from mongoengine import connect, disconnect
    connect(db=DB_NAME, host=get_mongo_uri())
    db_names = CurrentAlarm.objects._collection.database.list_collection_names()
    disconnect()
    assert "current_alarms" in db_names, (
        "Collection 'current_alarms' not found in MongoDB"
    )
    print(f"[PASS] MongoDB connected, collection 'current_alarms' exists")


@pytest.mark.perf
@pytest.mark.mongo
def test_mongo_bulk_insert_small():
    """Baseline: Insert 1,000 alarms into MongoDB."""
    from mongoengine import connect, disconnect
    connect(db=DB_NAME, host=get_mongo_uri())

    workflow_id = "69ae27073cc8c48198231a11"
    now = datetime.now()
    alarms = [
        CurrentAlarm(
            id=ObjectId(),
            automation_status="NEW",
            createdAt=now,
            updatedAt=now,
            deviceIp=f"172.27.163.{(i % 254) + 1}",
            hostName=f"Stress-Test-{i}",
            errorDetails=create_error_detail(workflow_id),
            errorEntity=f"FPC{i % 8}",
            fingerprint=f"FPC{i % 8}|172.27.163.{(i % 254) + 1}",
            lastTriggeredTime=now,
            logFile="",
            status="NEW",
            triggerAuto=True,
            workflowId=ObjectId(workflow_id),
        )
        for i in range(1000)
    ]

    start = time.time()
    for alarm in alarms:
        alarm.save()
    elapsed = time.time() - start

    throughput = calculate_throughput(len(alarms), elapsed)
    print(f"\n{'='*60}")
    print(f"TEST: Mongo Bulk Insert - 1,000 alarms")
    print(f"{'='*60}")
    print(f"Time: {format_duration(elapsed)}")
    print(f"Throughput: {throughput:.0f} docs/sec")

    for alarm in alarms:
        alarm.delete()
    disconnect()


@pytest.mark.perf
@pytest.mark.mongo
@pytest.mark.stress
def test_mongo_bulk_insert_large():
    """
    Stress test: Insert 50,000 alarms into MongoDB.
    """
    from mongoengine import connect, disconnect
    connect(db=DB_NAME, host=get_mongo_uri())

    workflow_id = "69ae27073cc8c48198231a11"
    now = datetime.now()
    count = MONGO_BULK_ALARM_COUNT

    alarms = [
        CurrentAlarm(
            id=ObjectId(),
            automation_status="NEW",
            createdAt=now,
            updatedAt=now,
            deviceIp=f"172.27.163.{(i % 254) + 1}",
            hostName=f"Stress-Test-{i}",
            errorDetails=create_error_detail(workflow_id),
            errorEntity=f"FPC{i % 8}",
            fingerprint=f"FPC{i % 8}|172.27.163.{(i % 254) + 1}",
            lastTriggeredTime=now,
            logFile="",
            status="NEW",
            triggerAuto=True,
            workflowId=ObjectId(workflow_id),
        )
        for i in range(count)
    ]

    start = time.time()
    for alarm in alarms:
        alarm.save()
    elapsed = time.time() - start

    throughput = calculate_throughput(len(alarms), elapsed)
    print(f"\n{'='*60}")
    print(f"TEST: Mongo Bulk Insert STRESS - {count} alarms")
    print(f"{'='*60}")
    print(f"Time: {format_duration(elapsed)}")
    print(f"Throughput: {throughput:.0f} docs/sec")

    assert elapsed < 300, f"Mongo insert took too long: {elapsed:.0f}s > 300s"

    for alarm in alarms:
        alarm.delete()
    disconnect()


@pytest.mark.perf
@pytest.mark.elk
@pytest.mark.mongo
@pytest.mark.stress
def test_end_to_end_query_and_insert(elk_index_name):
    """
    End-to-end: Query ES for logs → Create alarms in Mongo.
    """
    from mongoengine import connect, disconnect
    from elasticsearch import helpers as es_helpers

    es = Elasticsearch(get_elk_url())
    device_ip = "172.27.163.230"

    logs = []
    for i in range(5000):
        logs.append({
            "_index": elk_index_name,
            "_source": {
                "@timestamp": datetime.utcnow().isoformat() + "Z",
                "host": device_ip,
                "severity": "MAJOR" if i % 2 == 0 else "WARNING",
                "message": f"Test log entry #{i} for stress test",
                "device_ip": device_ip,
                "error_entity": f"FPC{i % 8}",
                "fingerprint": f"FPC{i % 8}|{device_ip}",
            },
        })

    es_helpers.bulk(es, logs)
    es.indices.refresh(index=elk_index_name)

    start = time.time()
    resp = es.search(
        index=elk_index_name,
        body={
            "query": {
                "bool": {
                    "filter": [
                        {"term": {"host.keyword": device_ip}},
                        {"range": {"@timestamp": {"gte": "now-1h", "lte": "now"}}},
                    ]
                }
            },
            "size": 10000,
        },
    )
    query_time = time.time() - start
    hits = resp["hits"]["hits"]
    print(f"\n[Step 1] ES query returned {len(hits)} hits in {format_duration(query_time)}")

    connect(db=DB_NAME, host=get_mongo_uri())
    workflow_id = "69ae27073cc8c48198231a11"
    now = datetime.now()

    alarms_created = 0
    mongo_start = time.time()
    for hit in hits:
        source = hit["_source"]
        alarm = CurrentAlarm(
            id=ObjectId(),
            automation_status="NEW",
            createdAt=now,
            updatedAt=now,
            deviceIp=source.get("device_ip", device_ip),
            hostName=f"Auto-{source.get('host', 'unknown')}",
            errorDetails=create_error_detail(workflow_id),
            errorEntity=source.get("error_entity", "UNKNOWN"),
            fingerprint=source.get("fingerprint", "unknown"),
            lastTriggeredTime=now,
            status="NEW",
            triggerAuto=True,
            workflowId=ObjectId(workflow_id),
        )
        alarm.save()
        alarms_created += 1

    mongo_elapsed = time.time() - mongo_start
    mongo_throughput = calculate_throughput(alarms_created, mongo_elapsed)
    total_elapsed = time.time() - start

    print(f"[Step 2] Created {alarms_created} alarms in {format_duration(mongo_elapsed)}")
    print(f"[Step 2] Mongo throughput: {mongo_throughput:.0f} docs/sec")
    print(f"[TOTAL] End-to-end: {format_duration(total_elapsed)}")

    for hit in hits:
        CurrentAlarm.objects(fingerprint=hit["_source"].get("fingerprint", "")).delete()
    disconnect()

    assert alarms_created > 0, "No alarms were created from ES logs"