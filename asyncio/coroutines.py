# # async -> creates the coroutines
# # await -> pauses the coroutines

import asyncio


# #  when we add async to the function, it becomes coroutines
async def square(value: int) -> int :
    return value * value 

# #  A calling coroutine returns a coroutine object that will be run later.
# result = square(69)
# print(result) # <coroutine object square at 0x0000019324045480>

# # asyncio.run(coroutine()) --- it execute the coroutine and return the result
# result =  asyncio.run(square(69))
# print(result)

# # in the main function: first, call the square coroutines using the await keyword. the await keyword pauses the 
# # execution of main() coroutines and wait for the square coroutine to complete and returns its result

# ! we can't use the await keywords outside the coroutines
async def main():
    x = await square(69)
    print(f"square: {x}")

    y = await square(10)
    print(f"square: {y}")

if __name__ == "__main__":
    asyncio.run(main())

