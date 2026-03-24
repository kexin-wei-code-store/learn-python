import asyncio


async def download(name, seconds):
    print(f"  start {name}")
    await asyncio.sleep(seconds)  # like time.sleep but lets other tasks run
    print(f"  done  {name}")
    return f"{name} finished"


async def main():
    # Sequential: one at a time
    print("=== Sequential ===")
    result = await download("A", 2)
    print(result)
    # This waits 2s, then moves on. Boring.

    # TODO: run A, B, C concurrently using asyncio.gather()
    # Hint: asyncio.gather(coroutine1, coroutine2, coroutine3)
    # It returns a list of results.
    print("\n=== Concurrent ===")
    # your code here
    results = await asyncio.gather(
        download("A", 2),
        download("B", 2),
        download("C", 2),
    )
    for r in results:
        print(r)


asyncio.run(main())
