
import time
import asyncio
from timeit import default_timer as timer


async def run_task(name, seconds):
    print(f"{name} starts at: {timer()}")

    await asyncio.sleep(seconds)

    print(f"{name} completed at: {timer()}")


async def main():
    start = timer()

    await asyncio.gather(
        run_task('task1', 2),
        run_task('task2', 3),
        run_task('task3', 4)
    )

    end = timer()

    print(f"\nTotal time taken: {end - start:.2f} s")


asyncio.run(main())

