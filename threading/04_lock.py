import time
import random
import threading
from concurrent.futures import ThreadPoolExecutor

counter = 0
lock = threading.Lock()


def increment_broken():
    global counter
    for _ in range(10_000):
        temp = counter
        time.sleep(random.uniform(0, 0.0001))
        counter = temp + 1


def increment_safe():
    global counter
    for _ in range(10_000):
        # TODO: use `lock` to make this safe
        # Hint: use `with lock:` to wrap the read-write
        with lock:
            temp = counter
            time.sleep(random.uniform(0, 0.0001))
            counter = temp + 1


# Broken version
print("=== Without Lock ===")
counter = 0
with ThreadPoolExecutor(max_workers=3) as e:
    e.submit(increment_broken)
    e.submit(increment_broken)
    e.submit(increment_broken)
print(f"Counter: {counter}  (expected: 30000)")

# TODO: fix increment_safe, then uncomment:
print("\n=== With Lock ===")
counter = 0
with ThreadPoolExecutor(max_workers=3) as e:
    e.submit(increment_safe)
    e.submit(increment_safe)
    e.submit(increment_safe)
print(f"Counter: {counter}  (expected: 30000)")
