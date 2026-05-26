"""
Configuration module - reads from .env file.
"""
import os
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

# MongoDB
DB_NAME = os.getenv("DB_NAME", "auto_detect_incident_administrator")
DB_HOST = os.getenv("DB_HOST", "172.27.216.145")
DB_PORT = int(os.getenv("DB_PORT", 27017))
DB_USER = os.getenv("DB_USER", "admin")
DB_PASS = os.getenv("DB_PASS", "123456aA@")

# Elasticsearch / ELK
ELK_HOST = os.getenv("ELK_HOST", "172.27.216.145")
ELK_PORT = int(os.getenv("ELK_PORT", 9200))
ELK_SCHEMA = os.getenv("ELK_SCHEMA", "http")

# API
LOGIN_URL = os.getenv("LOGIN_URL", "https://172.27.216.145:3200/netmation/api/login")
BASE_API_URL = os.getenv("BASE_API_URL", "https://172.27.216.145:3200/netmation/api")
BASIC_USERNAME = os.getenv("BASIC_USERNAME", "trangnq38")
BASIC_PASSWORD = os.getenv("BASIC_PASSWORD", "123456aA@")

# RabbitMQ
RABBIT_HOST = os.getenv("RABBIT_HOST", "172.27.216.145")
RABBIT_PORT = int(os.getenv("RABBIT_PORT", 5672))
RABBIT_USER = os.getenv("RABBIT_USER", "admin")
RABBIT_PASS = os.getenv("RABBIT_PASS", "123456aA@")
RABBIT_QUEUE = os.getenv("RABBIT_QUEUE", "current_alarms_handle")

# Redis
REDIS_HOST = os.getenv("REDIS_HOST", "172.27.216.145")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))
REDIS_DB = int(os.getenv("REDIS_DB", 0))
REDIS_CHANNEL = os.getenv("REDIS_CHANNEL", "alarm_impact_notify")


def get_mongo_uri() -> str:
    """Build MongoDB URI from config."""
    from urllib.parse import quote_plus
    if DB_USER and DB_PASS:
        return (
            f"mongodb://{quote_plus(DB_USER)}:{quote_plus(DB_PASS)}"
            f"@{DB_HOST}:{DB_PORT}/{DB_NAME}?authSource=admin"
        )
    return f"mongodb://{DB_HOST}:{DB_PORT}/{DB_NAME}"


def get_elk_url() -> str:
    """Build Elasticsearch URL from config."""
    return f"{ELK_SCHEMA}://{ELK_HOST}:{ELK_PORT}"