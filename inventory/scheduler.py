"""Background restock scheduling (legacy asyncio usage)."""
import asyncio


def run_restock_jobs(jobs):
    """Run coroutine jobs and return their results in order."""
    loop = asyncio.get_event_loop()
    return loop.run_until_complete(asyncio.gather(*jobs))


async def restock(sku, quantity, delay=0):
    await asyncio.sleep(delay)
    return (sku, quantity)
