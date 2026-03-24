import time
from concurrent.futures import ThreadPoolExecutor


def download(name):
    print(f"  start {name}")
    time.sleep(2)
    print(f"  done  {name}")
    return f"{name} finished"


sites = ["A", "B", "C", "D", "E", "F"]

# TODO: use pool.map() to download all 6 sites
# pool.map(function, list_of_args) — like map() but parallel
#
# Question: if max_workers=3 and there are 6 tasks,
# how long will it take? Run it and find out.
print("=== Parallel with map ===")
start = time.time()
# your code here

with ThreadPoolExecutor(max_workers=3) as e:
    results = e.map(download, sites)
    for r in results:
        print(r)

print(f"Total: {time.time() - start:.1f}s")
