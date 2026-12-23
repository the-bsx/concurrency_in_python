import asyncio
from asyncio.exceptions import CancelledError
import time

# # task = asyncio.create_task(coroutine())
# # result = await task

# if coroutine() takes forever then program will be waiting for the await statement to finish without obtaining any result
# To resolve this issue, we can cancel the task using cancel() method of Task object. when cancelled it will raised the CancelledError 
# exception when awit. program example

async def call_api(message, result = 1000, delay = 3):
    print(message)
    await asyncio.sleep(delay)
    return result 

async def main():

    task = asyncio.create_task(call_api('Calling API...', result=2000, delay = 5))

    if not task.done():
        print("cancelling the task")
        task.cancel()

    try:
        await task 
    except CancelledError:
        print("Task has been cancelled")

    
if __name__ == "__main__":
    asyncio.run(main())
        