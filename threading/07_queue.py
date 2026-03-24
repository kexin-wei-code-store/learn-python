import time
import threading
from queue import Queue

# Producer/Consumer pattern:
# - Producer threads create data and put it on a queue
# - Consumer threads take data off the queue and process it


def producer(name, q):
    for i in range(3):
        item = f"{name}-item{i}"
        time.sleep(0.5)  # simulate producing
        q.put(item)
        print(f"  [producer {name}] put: {item}")
    q.put(None)  # signal: "I'm done"


def consumer(q, total_producers):
    done_count = 0
    while done_count < total_producers:
        item = q.get()  # blocks until something is available
        if item is None:
            done_count += 1
            continue
        print(f"  [consumer] got: {item}")
        time.sleep(0.3)  # simulate processing


# TODO: create a Queue, start 2 producer threads and 1 consumer thread
# Hints:
#   - q = Queue()
#   - threading.Thread(target=producer, args=("A", q))
#   - thread.start() to begin, thread.join() to wait for it
print("=== Producer/Consumer ===")
# your code here
q = Queue()
t1 = threading.Thread(target=producer, args=("A", q))
t2 = threading.Thread(target=producer, args=("B", q))
t3 = threading.Thread(target=consumer, args=(q, 2))
t1.start()
t2.start()
t3.start()
t1.join()
t2.join()
t3.join()
