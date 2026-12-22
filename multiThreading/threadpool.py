# # Thread pool is a pattern of achiving the concurrency of execution of program
# #  A thread pool allows you to automatically manage a pool of threads efficiently

import time
from concurrent.futures import ThreadPoolExecutor


def task(id):
    print(f"starting the task: {id}")
    time.sleep(1)
    return f"done with task: {id}"

start = time.perf_counter()

with ThreadPoolExecutor() as executor:

    # # using submit() method example
    # # task with id 1
    # f1 = executor.submit(task, 1)
    
    # # task with id 2
    # f2 = executor.submit(task ,2)
    
    # # result() method returns the result of asynchronous operations 
    # # exception() method returns the exception of asynchronous operations in case an exception occurs
    # print(f1.result())
    # print(f2.result())

    # # using the map() method
    
    results = executor.map(task, [1, 2])
    for result in results:
        print(result)
        
finish = time.perf_counter()

print(f"It took {finish - start} second(s) to finish.")