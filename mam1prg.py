
import asyncio

async def main():

    task = asyncio.create_task(fn2())

    print("one")
    # await asyncio.sleep(1)
    # await fn2()

    print("four")

    await asyncio.sleep(4)
    
    
    print("FIVE")
    await asyncio.sleep(1)
    await task

async def fn2():

    await asyncio.sleep(1)
    print("two")

    await asyncio.sleep(3)
    print("three")


asyncio.run(main())
