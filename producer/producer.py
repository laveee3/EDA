import json
import random
import uuid
import time

from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers="redpanda:9092",
    value_serializer=lambda v: json.dumps(v).encode()
)

EVENT_TYPES = [
    "OrderCreated",
    "PaymentDone",
    "RefundIssued"
]

TENANTS = [
    "client_a",
    "client_b",
    "client_c"
]

AMOUNTS = [10, 25, 50, 100, 200]

for i in range(200):
    order_id = str(uuid.uuid4())

    event = {
        "eventId": str(uuid.uuid4()),
       	"correlationId": order_id,
        "tenantId": random.choice(TENANTS),
        "eventType": random.choice(EVENT_TYPES),
        "amount": random.choice(AMOUNTS),
        "timestamp": int(time.time())
    }

    producer.send("raw-events", event)

producer.flush()

print("Produced 200 events")