import asyncio


async def download(name, seconds):
    print(f"  start {name}")
    await asyncio.sleep(seconds)
    print(f"  done  {name}")
    return f"{name} finished"


async def main():
    # gather() waits for ALL tasks before continuing.
    # But what if you want to start a task and keep doing other work?

    # asyncio.create_task() starts a task in the background
    # task = asyncio.create_task(download("A", 2))
    # ... do other stuff while A is running ...
    # result = await task  ← get the result when you need it

    # TODO: start downloads A(3s), B(1s), C(2s) with create_task
    # While they run, print "doing other work..." every 0.5s for 2 seconds
    # Then await all three tasks and print their results
    print("=== create_task ===")
    # your code here
    tasks = []
    tasks.append(asyncio.create_task(download("A", 3)))
    tasks.append(asyncio.create_task(download("B", 1)))
    tasks.append(asyncio.create_task(download("C", 2)))

    for _ in range(4):
        print("doing other work...")
        await asyncio.sleep(0.5)

    for t in tasks:
        result = await t


asyncio.run(main())
