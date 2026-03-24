import time
from concurrent.futures import ThreadPoolExecutor
from threading import Semaphore


def download(name):
    print(f"  start {name}")
    time.sleep(1)
    print(f"  done  {name}")
    return f"{name} finished"


sem = Semaphore(2)


def download_limited(name):
    with sem:
        print(f"  start {name}")
        time.sleep(1)
        print(f"  done  {name}")
        return f"{name} finished"


sites = ["A", "B", "C", "D", "E", "F"]

# max_workers=6 means all 6 run at once.
# But what if the server only allows 2 connections at a time?
# A Semaphore limits how many threads can run a section simultaneously.
#
# sem = Semaphore(2)  ← allows 2 at a time
# with sem:           ← blocks if 2 are already inside
#     ...

# TODO: modify download to use a Semaphore so only 2 run at a time
# Expected: ~3 seconds (3 batches of 2), not ~1 second (all 6 at once)
print("=== Without Semaphore (all at once) ===")
start = time.time()
with ThreadPoolExecutor(max_workers=6) as pool:
    list(pool.map(download, sites))
print(f"Total: {time.time() - start:.1f}s\n")

# TODO: write download_limited() that uses a Semaphore(2)
# so only 2 downloads run at a time
# Hint: create sem = Semaphore(2), use `with sem:` inside the function
print("=== With Semaphore (2 at a time) ===")
start = time.time()
# your code here
with ThreadPoolExecutor(max_workers=6) as pool:
    list(pool.map(download_limited, sites))
print(f"Total: {time.time() - start:.1f}s")
