import asyncio


async def download(name):
    await asyncio.sleep(0.5)
    if name == "C":
        raise ConnectionError(f"{name}: server refused connection")
    return f"{name} finished"


sites = ["A", "B", "C", "D", "E"]


async def main():
    # TODO: what happens when one task in gather() fails?
    # Try it, then fix it.
    # Hint: gather() has a parameter called return_exceptions
    print("=== gather with error ===")
    results = await asyncio.gather(
        *[download(s) for s in sites], return_exceptions=True
    )
    print(results)


asyncio.run(main())
