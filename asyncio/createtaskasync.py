
# look at the api calling simulating code 

import asyncio
import time


async def call_api(message,result= 500, delay = 3):
    print(message)
    await asyncio.sleep(delay)

    return result


# here we use async await to write asynchronous code but can't run concurrently
# it will take around 6 seconds to execute
# async def main():

#     start = time.perf_counter()

#     price = await call_api("get stock price of GOOG...", 300)
#     print(price)

#     price = await call_api("get stock price of APPL...", 600)
#     print(price)

#     end = time.perf_counter()

#     print(f"it tooks {end - start} second(s)")


# # To run multiple operations concurrently, we’ll need to use something called tasks

# ! Task:--- A task is a wrapper of a coroutines that shedules the coroutines to run on the event loop as soon as possible

# it will take around 3 seconds to execute
async def main():
    start = time.perf_counter()

    # crete_task() function returns a Task object
    task1 = asyncio.create_task(call_api("get stock price of GOOG...", 300))

    task2 = asyncio.create_task(call_api("get stock price of APPL...", 600))

    price = await task1
    print(price)

    price = await task2
    print(price)

    end = time.perf_counter()

    print(f"it tooks {end - start} second(s)")

    
if __name__ == "__main__":
    asyncio.run(main())

