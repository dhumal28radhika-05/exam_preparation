import asyncio
async def hello():
    print("hello student")
    print("lets learn about asyncio concept")

async def main():
    await hello()
asyncio.run(main())

