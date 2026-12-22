# # Defining thread-safe Counter class that uses threading Lock object

from threading import Lock, Thread
from time import perf_counter, sleep


class Counter:
    def __init__(self):
        self.value = 0
        self.lock = Lock()

    def increase(self, by):
        # independent operations should be outside of lock if possible
        sleep(0.4)
        # # put the read-modify-update inside the lock for shared variables 
        with self.lock:
            current_value = self.value
            current_value += by
            

            self.value = current_value
            print(f"Counter= {self.value}")


def main():
    start = perf_counter()
    counter = Counter()

    # create threads
    t1 = Thread(target= counter.increase, args= (10, ))
    t2 = Thread(target= counter.increase, args = (20, ))

    # start the threads
    t1.start()
    t2.start()


    # wait for threads to complete
    t1.join()
    t2.join()

    end = perf_counter()

    print(f"The final counter is: {counter.value}")
    print(f"Time taken: {end - start}")

if __name__ == "__main__":
        main()