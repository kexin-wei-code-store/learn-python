import time
import random
from concurrent.futures import ThreadPoolExecutor

counter = 0


def increment():
    global counter
    for _ in range(10_000):
        temp = counter                    # step 1: read
        time.sleep(random.uniform(0, 0.0001))  # force thread switch
        counter = temp + 1                # step 2: write stale value


print("=== Shared state (race condition) ===")
counter = 0

with ThreadPoolExecutor(max_workers=3) as e:
    e.submit(increment)
    e.submit(increment)
    e.submit(increment)

print(f"Counter: {counter}  (expected: 30000)")
