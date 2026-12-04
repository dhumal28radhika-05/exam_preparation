import asyncio
async def attendance(N):
    
    #await asyncio.sleep(3)
    print(f"mark attendance:  {N}")
    await asyncio.sleep(2)
    print(f"{N}: completed")# for list madhe print type return 
   # print("mark attendance of B")
    #await asyncio.sleep(2)
   # print("mark attendance of C")
async def main():
    results=await asyncio.gather(
        attendance("A"),
        attendance("B"),
        attendance("C"))
    print(results)
asyncio.run(main())
#await main jupyter nb
    