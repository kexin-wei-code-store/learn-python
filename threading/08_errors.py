import time
from concurrent.futures import ThreadPoolExecutor


def download(name):
    time.sleep(0.5)
    if name == "C":
        raise ConnectionError(f"{name}: server refused connection")
    return f"{name} finished"


sites = ["A", "B", "C", "D", "E"]

# TODO: submit all 5 downloads. One will fail.
# What happens to the error? Try two things:
#
# 1. Submit all, then call .result() on each — what happens?
# 2. Submit all, but DON'T call .result() — what happens?
print("=== Where does the error go? ===")
with ThreadPoolExecutor(max_workers=3) as pool:
    futures = [pool.submit(download, s) for s in sites]
    # your code here — try printing each future's result
    for f in futures:
        try:
            print(f.result())
        except Exception as e:
            print(f"    Error:{e}")
