import os

FILE = "/app/data/processed_ids.txt"


def load_processed():

    if not os.path.exists(FILE):
        return set()

    with open(FILE) as f:
        return set(
            line.strip()
            for line in f
        )


def save_processed(event_id):

    with open(FILE, "a") as f:
        f.write(event_id + "\n")