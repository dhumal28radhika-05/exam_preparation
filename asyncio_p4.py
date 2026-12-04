import asyncio
async def square(n):
    return n*n
    await asyncio.sleep(3)
   # print("square",square)
async def cube(r):
    await asyncio.sleep(2)
    return r*r*r
    
async def main():
    results= await asyncio.gather(
        square(2),
        square(3),
        square(4) )
    r1= await asyncio.gather(
        cube(2),
        cube(4),
        cube(3)
    )
    print(results)
    print(r1)


asyncio.run(main())