import time
from concurrent.futures import ThreadPoolExecutor, as_completed


durations = {"A": 3.0, "B": 0.5, "C": 1.0, "D": 2.0, "E": 0.8}

def download(name):
    duration = durations[name]
    print(f"  start {name} (will take {duration:.1f}s)")
    time.sleep(duration)
    return f"{name} done in {duration:.1f}s"


sites = ["A", "B", "C", "D", "E"]

# Problem: pool.map() returns results in submission order.
# If A takes 3s and B takes 0.5s, you wait 3s before seeing B's result.
print("=== map (submission order) ===")
start = time.time()
with ThreadPoolExecutor(max_workers=3) as pool:
    for result in pool.map(download, sites):
        print(f"  [{time.time() - start:.1f}s] got: {result}")
print(f"All finished in {time.time() - start:.1f}s")

# TODO: use as_completed() to print results as soon as each finishes
# Hints:
#   - submit each task, store futures in a list
#   - for future in as_completed(futures): prints fastest first
print("\n=== as_completed (fastest first) ===")
start = time.time()
# your code here
with ThreadPoolExecutor(max_workers=3) as pool:
    futures = []
    for s in sites:
        futures.append(pool.submit(download, s))
    for f in as_completed(futures):
        print(f"  [{time.time() - start:.1f}s] got: {f.result()}")
print(f"All finished in {time.time() - start:.1f}s")
