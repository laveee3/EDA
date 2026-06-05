import time


def execute(fn, retries=3):

    delay = 1

    for _ in range(retries):

        try:
            return fn()

        except Exception:

            time.sleep(delay)

            delay *= 2

    raise Exception("Retry exhausted")