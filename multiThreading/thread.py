import time

# this will take around 2 second to complete
# def task():
#     print("starting a task")
#     time.sleep(1)
#     print("task completed")
# start_time = time.perf_counter()
# task()
# task()
# end_time = time.perf_counter()
# print(f"It tooks{end_time - start_time} to to task")
# after using threads it will take around one second
# # now we can incrase the efficiency by using threads to do fast
# syntax := new_thread = Thread(target = fn,  args = args_tuple)
from threading import Thread
from tracemalloc import start


def task():
    print("starting a task")
    time.sleep(1)
    print("task completed")

start_time = time.perf_counter()

# create new threads
t1 = Thread(target = task)
t2 = Thread(target = task)

# start the thread
t1.start()
t2.start()

# waits for the thread to complete
t1.join()
t2.join()


end_time = time.perf_counter()

print(f"It tooks{end_time - start_time} to to task")



# passing arguments to the threads


def work(id):
    print(f"starting the task {id}")
    time.sleep(1)
    print(f"task {id} is done")


start_time = time.perf_counter()

threads = []
# create and start 5 threads
for i in range(1, 6):
    t = Thread(target=  work, args = (i, ))
    threads.append(t)
    t.start()  # if thread.join() methods is called here then it will make it sequential

# waits for the thread to complete
for t in threads:
    t.join()

end_time = time.perf_counter()

print(f"it takes {end_time - start_time} to complete")