"""
Performance & Stress Test Configuration.
All thresholds and limits are centralized here for easy tuning.
"""

# ============================================
# Test 1: RabbitMQ Queue Workload
# ============================================
RABBITMQ_SMALL_COUNT = 100
RABBITMQ_SMALL_INTERVAL_MS = 100

RABBITMQ_MEDIUM_COUNT = 1_000
RABBITMQ_MEDIUM_INTERVAL_MS = 50

RABBITMQ_LARGE_COUNT = 10_000
RABBITMQ_LARGE_INTERVAL_MS = 10

RABBITMQ_BURST_COUNT = 50_000
RABBITMQ_BURST_INTERVAL_MS = 0

# Maximum acceptable queue depth before consumer falls behind
RABBITMQ_MAX_DEPTH_THRESHOLD = 1000

# Test workflow IDs to use for queue messages
WORKFLOW_IDS = [
    "69ae27073cc8c48198231a11",
    "69f087e53a5803423c12d132",
    "69aaaae3c8a8225aab396bea",
    "69aaab1f102c503f665c7e60",
    "69f1bfec668e86eef3880d8a",
]

# ============================================
# Test 2: ELK → MongoDB Processing
# ============================================
ELK_BULK_SMALL = 10_000
ELK_BULK_MEDIUM = 100_000
ELK_BULK_LARGE = 1_000_000
ELK_LOG_SIZE_BYTES = 1024

# MongoDB bulk insert
MONGO_BULK_ALARM_COUNT = 50_000

# ============================================
# Test 3: Redis Pub/Sub Impact
# ============================================
REDIS_PUB_SMALL = 100
REDIS_PUB_MEDIUM = 1_000
REDIS_PUB_LARGE = 10_000

# ============================================
# Performance Thresholds / SLIs
# ============================================
MAX_LATENCY_SECONDS = 5.0
MIN_THROUGHPUT_MSGS_PER_SEC = 100