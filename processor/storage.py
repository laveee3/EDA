import csv
import os

DATA_DIR = "/app/data"

ROUTES = {

    "OrderCreated": "orders.csv",

    "PaymentDone": "payments.csv",

    "RefundIssued": "refunds.csv"
}


def save_event(event):

    file_name = ROUTES[event["eventType"]]

    path = os.path.join(DATA_DIR, file_name)

    file_exists = os.path.exists(path)

    with open(path, "a", newline="") as f:

        writer = csv.DictWriter(
            f,
            fieldnames=event.keys()
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow(event)