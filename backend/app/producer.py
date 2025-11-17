import pika
import json
from .config import RABBITMQ_URL

params = pika.URLParameters(RABBITMQ_URL)

class Producer:
    def __init__(self):
        self._conn = pika.BlockingConnection(params)
        self._channel = self._conn.channel()
        self._channel.queue_declare(queue='file_tasks', durable=True)


def publish(self, message: dict):
    body = json.dumps(message)
    self._channel.basic_publish(
        exchange='',
        routing_key='file_tasks',
        body=body,
        properties=pika.BasicProperties(delivery_mode=2)
)

def close(self):
    try:
        self._conn.close()
    except Exception:
        pass