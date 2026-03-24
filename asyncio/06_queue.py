import asyncio


async def producer(name, q):
    for i in range(3):
        item = f"{name}-item{i}"
        await asyncio.sleep(0.5)  # simulate producing
        await q.put(item)
        print(f"  [producer {name}] put: {item}")
    await q.put(None)  # signal: "I'm done"


async def consumer(q, total_producers):
    done_count = 0
    while done_count < total_producers:
        item = await q.get()  # waits until something is available
        if item is None:
            done_count += 1
            continue
        print(f"  [consumer] got: {item}")
        await asyncio.sleep(0.3)  # simulate processing


# TODO: create an asyncio.Queue, run 2 producers and 1 consumer
# Hint: same logic as threading version but with asyncio.gather()
async def main():
    print("=== Producer/Consumer ===")
    # your code here
    q = asyncio.Queue()
    results = await asyncio.gather(producer("A", q), producer("B", q), consumer(q, 2))


asyncio.run(main())
