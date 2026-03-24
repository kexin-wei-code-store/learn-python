import time
from concurrent.futures import ThreadPoolExecutor


def download(name, seconds):
    print(f"  start {name}")
    time.sleep(seconds)
    print(f"  done  {name}")
    return f"{name} finished"


# Sequential: ~6 seconds
print("=== Sequential ===")
start = time.time()
download("A", 2)
download("B", 2)
download("C", 2)
print(f"Total: {time.time() - start:.1f}s\n")

# TODO: use ThreadPoolExecutor to run all 3 in ~2 seconds
# Hints:
#   - ThreadPoolExecutor(max_workers=3) — use it with `with`
#   - pool.submit(function, arg1, arg2) — submits a task
#   - future.result() — gets the return value
print("=== Parallel ===")
start = time.time()
# your code here

with ThreadPoolExecutor(max_workers=3) as e:
    f1 = e.submit(download, "A", 2)
    f2 = e.submit(download, "B", 2)
    f3 = e.submit(download, "C", 2)
    print(f1.result())
    print(f2.result())
    print(f3.result())

print(f"Total: {time.time() - start:.1f}s")
