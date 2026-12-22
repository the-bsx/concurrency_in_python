# # race condition and lock in thread

# threads can  share memory  such as global variables
# example

import time
from threading import Lock, Thread



count = 0

def increment(value, lock):

    global count

    # with lock context
    with lock:
        
        local_count = count
        local_count += value
        time.sleep(0.1)
        count = local_count
        print(f"count: {count}")

def main():

    # create instance of lock
    lock = Lock()

    # create threads
    t1 = Thread(target=increment, args=(10, lock))
    t2 = Thread(target=increment, args=(20, lock))

    # start the thread
    t1.start()
    t2.start()

    # join the thread
    t1.join()
    t2.join()

    # final value of count will be  the value assigned on last called thread
    print(f"final count is : {count}")


if __name__ == "__main__":
    main()







# count = 0

# def increment(value, lock):

#     global count

#     # acquire the lock
#     lock.acquire()
    
#     local_count = count
#     local_count += value
#     time.sleep(0.1)
#     count = local_count
#     print(f"count: {count}")
#     lock.release()


# def main():

#     # create instance of lock
#     lock = Lock()

#     # create threads
#     t1 = Thread(target=increment, args=(10, lock))
#     t2 = Thread(target=increment, args=(20, lock))

#     # start the thread
#     t1.start()
#     t2.start()

#     # join the thread
#     t1.join()
#     t2.join()

#     # final value of count will be  the value assigned on last called thread
#     print(f"final count is : {count}")


# if __name__ == "__main__":
#     main()


