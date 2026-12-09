import time 
import asyncio


async def fetch_news():
    print("fetching news .... ")
    await asyncio.sleep(5)
    print("fetching news sucsecfull...")




async def fetch_data():
    print("fetching data .... ")
    await asyncio.sleep(8)
    print("fetching data sucsecfull...")



async def main():
    start= time.time()
    await asyncio.gather(fetch_news(),fetch_data())

    end= time.time()

    print(f"totel time - {end - start} " )



if __name__ == "__main__":
    asyncio.run(main())