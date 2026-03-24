import asyncio


async def download(name):
    print(f"  start {name}")
    await asyncio.sleep(1)
    print(f"  done  {name}")
    return f"{name} finished"


sem = asyncio.Semaphore(2)


async def wrapper(name):
    async with sem:
        return await download(name)


sites = ["A", "B", "C", "D", "E", "F"]


async def main():
    # All 6 at once: ~1 second
    print("=== Without Semaphore ===")
    results = await asyncio.gather(*[download(s) for s in sites])
    print()

    # TODO: use asyncio.Semaphore(2) so only 2 run at a time
    # Expected: ~3 seconds
    # Hint: create a wrapper function that does:
    #   async with sem:
    #       return await download(name)
    print("=== With Semaphore (2 at a time) ===")
    # your code here
    results = await asyncio.gather(*[wrapper(s) for s in sites])


asyncio.run(main())
