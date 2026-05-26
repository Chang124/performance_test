from datetime import datetime
from elasticsearch import Elasticsearch
from database.elasticsearch_client import get_elk_url
import time


es = Elasticsearch(get_elk_url())


index = "action-script"


def insert_log(log: dict):
    """Insert log vào Elasticsearch"""
    res = es.index(
        index=index,
        document=log
    )
    print(f"[ELK] Inserted log with id: {res['_id']}")
    return res["_id"]


index_workflow = "workflow_logs"




def get_workflow_logs(alarm_id: str):
    """
    Lấy tất cả log từ workflow_log index theo alarm_id
    """
    resp = es.search(
        index="workflow_logs",
        body={
            "query": {
                "term": {
                    "alarm_id.keyword": alarm_id
                }
            },
            "sort": [
                {"timestamp": {"order": "asc"}}  # theo thời gian tăng dần
            ],
            "size": 100  # tối đa 100 bản ghi, có thể tăng nếu cần
        }
    )
    hits = resp.get("hits", {}).get("hits", [])
    return [hit["_source"] for hit in hits]




def wait_get_workflow_logs(alarm_id, timeout=10):
    start = time.time()
    while time.time() - start < timeout:
        logs = get_workflow_logs(alarm_id)
        if logs:
            return logs
        time.sleep(1)
    return []  # timeout -> trả về rỗng