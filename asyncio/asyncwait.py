import time
import asyncio


class ApiError(Exception):
    pass

async def call_api(message, result = 100, delay = 3, raise_Exception = False):
    print(message)
    await asyncio.sleep(delay)
    if raise_Exception:
        raise ApiError
    else :
        return result


async def main():
    task1 = asyncio.create_task(call_api("calling API 1...", result = 1, delay = 1))
    task2 = asyncio.create_task(call_api("calling API 2...", result = 2, delay = 2, raise_Exception= True))
    task3 = asyncio.create_task(call_api("calling API 3...", result = 3, delay = 3))

    pending = (task1, task2, task3)

    while pending:
        done, pending = await asyncio.wait(
            pending,
            return_when= asyncio.FIRST_EXCEPTION
        )
        result = done.pop().result()
        print(result)

if __name__ == "__main__":
    asyncio.run(main())
    
    