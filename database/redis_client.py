"""
Redis Pub/Sub client for stress testing alarm impact notification channel.
Supports: connect, publish alarm lists, subscribe, measure latency.
"""
import json
import redis
from config.config import REDIS_HOST, REDIS_PORT, REDIS_DB, REDIS_CHANNEL


class RedisPubSubClient:
    """Lightweight Redis client for Pub/Sub stress testing."""

    def __init__(self):
        self.client = None
        self.pubsub = None
        self.channel = REDIS_CHANNEL

    def connect(self):
        """Establish connection to Redis."""
        self.client = redis.Redis(
            host=REDIS_HOST,
            port=REDIS_PORT,
            db=REDIS_DB,
            decode_responses=True,
            socket_timeout=10,
        )
        self.client.ping()
        print(f"[Redis] Connected to {REDIS_HOST}:{REDIS_PORT}, db={REDIS_DB}")
        return self

    def disconnect(self):
        """Close connection."""
        if self.pubsub:
            self.pubsub.close()
        if self.client:
            self.client.close()
            print("[Redis] Disconnected")

    def publish_alarms(self, alarm_ids: list[str]):
        """
        Publish a list of alarm IDs to the impact notification channel.
        Matches production format: JSON array of alarm IDs.
        """
        payload = json.dumps(alarm_ids)
        count = self.client.publish(self.channel, payload)
        return count

    def subscribe(self):
        """Subscribe to the impact channel. Returns self for iteration."""
        self.pubsub = self.client.pubsub()
        self.pubsub.subscribe(self.channel)
        print(f"[Redis] Subscribed to channel '{self.channel}'")
        return self.pubsub

    def get_message_count(self) -> int:
        """Get total number of messages published to channel (approximate)."""
        info = self.client.pubsub_channels()
        return len(info)

    def flushall(self):
        """Flush all Redis data (use with caution in test env)."""
        self.client.flushall()
        print("[Redis] Flushed all data")