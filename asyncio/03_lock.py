import asyncio

counter = 0
lock = asyncio.Lock()


async def increment():
    global counter
    for _ in range(10_000):
        async with lock:
            temp = counter
            await asyncio.sleep(0)  # yields control, like the thread switch
            counter = temp + 1


# TODO: run increment() 3 times concurrently with asyncio.gather()
# Will there be a race condition? Run it and see.
async def main():
    global counter
    counter = 0
    # your code here
    results = await asyncio.gather(increment(), increment(), increment())
    print(f"Counter: {counter}  (expected: 30000)")


asyncio.run(main())
