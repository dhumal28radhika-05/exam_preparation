import asyncio
async def task(name):
    t2=asyncio.create_task(fn2(name))
    await asyncio.sleep(1)
    print(f"{name} started")
    await asyncio.sleep(3)
    print(f"{name}completed")
    await t2
   # await asyncio.sleep(1)
async def fn2(name):
    print(f"{name}child started")
    await asyncio.sleep(1)
    print(f"{name} child completed")
async def main():
     #await asyncio.gather(
     task("Task1")
     task("Task2")
     task("Task3")
     task("Task4")
asyncio.run(main())
#asyncio.run(task("Task2"))
#asyncio.run(task("Task3"))
#asyncio.run(task("Task4"))