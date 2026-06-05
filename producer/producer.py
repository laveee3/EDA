import json
import time
import uuid
import random

from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers="redpanda:9092",
    value_serializer=lambda v: json.dumps(v).encode()
)

TENANTS = ["client_a", "client_b", "client_c"]
AMOUNTS = [10, 25, 50, 100, 200]

TOTAL_ORDERS = 100

for _ in range(TOTAL_ORDERS):

    correlation_id = str(uuid.uuid4())
    tenant_id = random.choice(TENANTS)

    # OrderCreated (100%)
    producer.send(
        "raw-events",
        {
            "eventId": str(uuid.uuid4()),
            "correlationId": correlation_id,
            "tenantId": tenant_id,
            "eventType": "OrderCreated",
            "amount": random.choice(AMOUNTS),
            "timestamp": int(time.time())
        }
    )

    # PaymentDone (~80%)
    if random.random() < 0.80:

        producer.send(
            "raw-events",
            {
                "eventId": str(uuid.uuid4()),
                "correlationId": correlation_id,
                "tenantId": tenant_id,
                "eventType": "PaymentDone",
                "amount": random.choice(AMOUNTS),
                "timestamp": int(time.time())
            }
        )

        # RefundIssued (~10% of paid orders)
        if random.random() < 0.10:

            producer.send(
                "raw-events",
                {
                    "eventId": str(uuid.uuid4()),
                    "correlationId": correlation_id,
                    "tenantId": tenant_id,
                    "eventType": "RefundIssued",
                    "amount": random.choice(AMOUNTS),
                    "timestamp": int(time.time())
                }
            )

producer.flush()
print("Events generated successfully")