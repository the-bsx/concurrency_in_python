# # to wait for a task to complete with a time out 
# # we can use the asyncio.wait_for() function
# when timeout occurs, the asyncio.wait_for() function cancel the task and raise the TimeoutError exception
# otherwise it returnst the result of the task


import asyncio


async def call_api(message, result = 1000, delay = 3):
    print(message)
    await asyncio.sleep(delay)
    return result 

# async def main():

#     task1 = asyncio.create_task(call_api('Calling API...', result=2000, delay = 5))
    
#     MAX_TIMEOUT = 3
#     try:
#         await asyncio.wait_for(task1, timeout= MAX_TIMEOUT)
#     except TimeoutError:
        # print("The task was cancelld due to timeout")

# # Sometimes, you may want to inform users that a task is taking longer than expected after a certain amount of time but
# # not cancel the task when a timeout is exceeded.

    
        


# if __name__ == "__main__":
#     asyncio.run(main())




# try :
#     await asyncio.wait_for(asyncio.shield(task2), timeout= MAX_TIMEOUT)
# except TimeoutError:
#     print("The task is taking more time than usual but will be completed soon")
#     result = await task2
#     print(result)



async def main():

    task2 = asyncio.create_task(call_api('Calling API...', result=2000, delay = 5))
    
    MAX_TIMEOUT = 3
    
# # Sometimes, you may want to inform users that a task is taking longer than expected after a certain amount of time but
# # not cancel the task when a timeout is exceeded.

    try :
        await asyncio.wait_for(asyncio.shield(task2), timeout= MAX_TIMEOUT)
    except TimeoutError:
        print("The task is taking more time than usual but will be completed soon")
        result = await task2
        print(result)
    

if __name__ == "__main__":
    asyncio.run(main())

