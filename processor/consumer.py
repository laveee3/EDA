import json

from kafka import KafkaConsumer
from kafka import KafkaProducer

from jsonschema import validate
from jsonschema.exceptions import ValidationError

from schema import EVENT_SCHEMA
from storage import save_event
from retry import execute

from idempotency import (
    load_processed,
    save_processed
)

consumer = KafkaConsumer(
    "raw-events",
    bootstrap_servers="redpanda:9092",
    group_id="processor-group",
    auto_offset_reset="earliest",
    enable_auto_commit=False,
    value_deserializer=lambda v: v.decode()
)

dlq_producer = KafkaProducer(
    bootstrap_servers="redpanda:9092",
    value_serializer=lambda v:
        json.dumps(v).encode()
)

processed_ids = load_processed()

for msg in consumer:

    event = json.loads(msg.value)

    try:

        validate(
            instance=event,
            schema=EVENT_SCHEMA
        )

    except ValidationError:

        dlq_producer.send(
            "dead-letter-events",
            {
                "reason": "schema_validation_failed",
                "event": event
            }
        )

        consumer.commit()

        continue

    event_id = event["eventId"]

    if event_id in processed_ids:

        print(
            f"Duplicate skipped: {event_id}"
        )

        consumer.commit()

        continue

    try:

        execute(
            lambda: save_event(event)
        )

        save_processed(event_id)

        processed_ids.add(event_id)

        consumer.commit()

        print(
            f"Processed {event_id}"
        )

    except Exception:

        dlq_producer.send(
            "dead-letter-events",
            {
                "reason": "retry_exhausted",
                "event": event
            }
        )

        consumer.commit()