"""
RabbitMQ client for stress testing the current_alarms_handle queue.
Supports: connect, publish msgpack messages, consume, cleanup.
"""
import msgpack
import pika
from config.config import RABBIT_HOST, RABBIT_PORT, RABBIT_USER, RABBIT_PASS, RABBIT_QUEUE


class RabbitMQClient:
    """Lightweight RabbitMQ client for publishing/consuming test messages."""

    def __init__(self):
        self.connection = None
        self.channel = None
        self.queue = RABBIT_QUEUE

    def connect(self):
        """Establish connection to RabbitMQ."""
        credentials = pika.PlainCredentials(RABBIT_USER, RABBIT_PASS)
        parameters = pika.ConnectionParameters(
            host=RABBIT_HOST,
            port=RABBIT_PORT,
            credentials=credentials,
            heartbeat=600,
            blocked_connection_timeout=300,
        )
        self.connection = pika.BlockingConnection(parameters)
        self.channel = self.connection.channel()
        self.channel.queue_declare(queue=self.queue, durable=True)
        print(f"[RabbitMQ] Connected to {RABBIT_HOST}:{RABBIT_PORT}, queue={self.queue}")
        return self

    def disconnect(self):
        """Close connection."""
        if self.connection and self.connection.is_open:
            self.connection.close()
            print("[RabbitMQ] Disconnected")

    def publish_message(self, alarm_id: str, workflow_id: str):
        """
        Publish a single msgpack-encoded message to the queue.
        Matches the production format: {alarm_id, workflow_id}
        """
        body = msgpack.packb({
            "alarm_id": alarm_id,
            "workflow_id": workflow_id,
        })
        self.channel.basic_publish(
            exchange="",
            routing_key=self.queue,
            body=body,
            properties=pika.BasicProperties(
                delivery_mode=2,
            ),
        )

    def publish_batch(self, messages: list[tuple[str, str]], interval_ms: float = 0):
        """
        Publish multiple messages.
        
        Args:
            messages: List of (alarm_id, workflow_id) tuples
            interval_ms: Delay between messages (ms). 0 = burst.
        """
        import time
        for i, (alarm_id, workflow_id) in enumerate(messages):
            self.publish_message(alarm_id, workflow_id)
            if interval_ms > 0:
                time.sleep(interval_ms / 1000.0)
            if (i + 1) % 1000 == 0:
                print(f"[RabbitMQ] Published {i + 1}/{len(messages)} messages")

    def get_queue_depth(self) -> int:
        """Get current number of messages in queue."""
        if not self.channel:
            return 0
        queue_info = self.channel.queue_declare(queue=self.queue, durable=True, passive=True)
        return queue_info.method.message_count

    def purge_queue(self):
        """Purge all messages from the queue (use with caution!)."""
        if self.channel:
            self.channel.queue_purge(queue=self.queue)
            print(f"[RabbitMQ] Purged queue {self.queue}")