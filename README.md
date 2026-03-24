# Python Parallel Computing Practice

Hands-on exercises for learning Python's concurrency and parallelism.

## Structure

### threading/
| File | Topic |
|------|-------|
| 01_basics.py | ThreadPoolExecutor, submit, result |
| 02_map.py | pool.map for multiple tasks |
| 03_race_condition.py | Shared state problem |
| 04_lock.py | Fixing races with Lock |
| 05_as_completed.py | Processing results as they finish |
| 06_semaphore.py | Limiting concurrent threads |
| 07_queue.py | Producer/consumer with Queue |
| 08_errors.py | Error handling in threads |

### asyncio/
| File | Topic |
|------|-------|
| 01_basics.py | async/await, gather |
| 02_race_condition.py | Races happen with await too |
| 03_lock.py | asyncio.Lock |
| 04_create_task.py | Fire-and-forget tasks |
| 05_semaphore.py | Limiting concurrency |
| 06_queue.py | Async producer/consumer |
| 07_errors.py | Error handling, return_exceptions |

### Other
- `comparison.py` — threading vs asyncio side-by-side benchmark
