import asyncio
async def greet():
   # await asyncio.sleep()
    print("Good Morning")
    await asyncio.sleep(2)
    print("Good Evening")
    await asyncio.sleep(1)
    print("Good Night")
   # await asyncio.sleep(3)
async def main():
    await greet()
asyncio.run(main())