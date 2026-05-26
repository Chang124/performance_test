from elasticsearch import Elasticsearch
from config.config import ELK_HOST, ELK_PORT, ELK_SCHEMA


_client = Elasticsearch(
    hosts=[{"host": ELK_HOST, "port": ELK_PORT, "scheme": ELK_SCHEMA}]
)


def get_elk_url():
    return f"{ELK_SCHEMA}://{ELK_HOST}:{ELK_PORT}"


def create():
    global _client
    es_address = get_elk_url()
    print(f"Đang kết nối tới: {es_address}")
    _client = Elasticsearch(es_address)
    return _client


def get_client():
    global _client
    if _client is None:
        raise RuntimeError("Elasticsearch client chưa được khởi tạo. Gọi create() trước.")
    return _client


def check_connection():
    client = get_client()
    try:
        info = client.info()
        print("Kết nối Elasticsearch thành công")
        print(info)
        return True
    except Exception as e:
        print(f"Lỗi khi kết nối Elasticsearch: {e}")
        return False
