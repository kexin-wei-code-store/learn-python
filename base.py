import time


def download(name, seconds):
    print(f"  start {name}")
    time.sleep(seconds)  # pretend we're waiting for a server
    print(f"  done  {name}")


# Sequential: one at a time
print("=== Sequential ===")
start = time.time()
download("A", 2)
download("B", 2)
download("C", 2)
print(f"Total: {time.time() - start:.1f}s\n")
