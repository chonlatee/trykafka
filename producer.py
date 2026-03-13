import json
import uuid
import random
import time

from confluent_kafka import Producer

producer_config = {'bootstrap.servers': 'localhost:9092'}

producer = Producer(producer_config)



def delivery_report(err, msg):
    if err:
        print(f"delivery failed: {err}")
    else:
        print(f"delivery success {msg.value().decode("utf-8")}")

for i in range(100):
    time.sleep(1)
    order = {
        "order_id": str(uuid.uuid4()),
        "user": "neng",
        "item": "mushroom pizza",
        "quantity": random.randint(1, 20)
    }

    value = json.dumps(order).encode("utf-8")
    producer.produce(
        topic="orders", 
        value=value,
        callback=delivery_report
    )

    producer.flush()