import time
import threading
import asyncio
from concurrent.futures import ThreadPoolExecutor

counter = 0
ITERATIONS = 10_000

# ============ THREADING ============

thread_lock = threading.Lock()


def thread_increment():
    global counter
    for _ in range(ITERATIONS):
        with thread_lock:
            temp = counter
            counter = temp + 1


def run_threading():
    global counter
    counter = 0
    start = time.time()
    with ThreadPoolExecutor(max_workers=3) as pool:
        pool.submit(thread_increment)
        pool.submit(thread_increment)
        pool.submit(thread_increment)
    elapsed = time.time() - start
    print(f"  Counter: {counter}  Time: {elapsed:.3f}s")


# ============ ASYNCIO ============

async_lock = asyncio.Lock()


async def async_increment():
    global counter
    for _ in range(ITERATIONS):
        async with async_lock:
            temp = counter
            counter = temp + 1


async def run_asyncio():
    global counter
    counter = 0
    start = time.time()
    await asyncio.gather(async_increment(), async_increment(), async_increment())
    elapsed = time.time() - start
    print(f"  Counter: {counter}  Time: {elapsed:.3f}s")


# ============ RUN BOTH ============

print("=== Threading with Lock ===")
run_threading()

print("\n=== Asyncio with Lock ===")
asyncio.run(run_asyncio())
