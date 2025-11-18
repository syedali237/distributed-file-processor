import pika
import json
import time
from motor.motor_asyncio import AsyncIOMotorClient
import asyncio
from config import RABBITMQ_URL, MONGO_URI, MONGO_DB, PROCESS_DIR
from processor import process_file

params = pika.URLParameters(RABBITMQ_URL)

# Use a blocking connection for RabbitMQ (Pika) and use asyncio for Mongo updates
def main():
    conn = pika.BlockingConnection(params)
    ch = conn.channel()
    ch.queue_declare(queue='file_tasks', durable=True)
    ch.basic_qos(prefetch_count=1)


    mongo_client = AsyncIOMotorClient(MONGO_URI)
    db = mongo_client[MONGO_DB]


    def callback(ch, method, properties, body):
        message = json.loads(body)
        task_id = message['task_id']
        filepath = message['filepath']
        print(f"[x] Received task {task_id} -> {filepath}")
        # update status -> processing
        asyncio.get_event_loop().run_until_complete(
        db.tasks.update_one({'_id': task_id}, {'$set': {'status': 'processing'}})
        )

        try:
            result = process_file(filepath, str(PROCESS_DIR))
            asyncio.get_event_loop().run_until_complete(
            db.tasks.update_one({'_id': task_id}, {'$set': {'status': 'done', 'result': result}})
            )
            print(f"[✓] Processed {task_id}")
            ch.basic_ack(delivery_tag=method.delivery_tag)
        except Exception as e:
            print(f"[!] Error processing {task_id}: {e}")
            asyncio.get_event_loop().run_until_complete(
            db.tasks.update_one({'_id': task_id}, {'$set': {'status': 'failed', 'error': str(e)}})
            )
            ch.basic_ack(delivery_tag=method.delivery_tag)


        ch.basic_consume(queue='file_tasks', on_message_callback=callback)
        print(' [*] Waiting for messages. To exit press CTRL+C')
        ch.start_consuming()


if __name__ == '__main__':
    main()