
from threading import Event, Thread
from time import sleep


# # simple example
def task(event: Event, id: int) -> None:
     print(f"Thread {id} started. waiting for the signal")
     event.wait()
     print(f"Recived signal. The thread {id} was completed.")
     
def main() -> None: 
    event = Event()

    t1 = Thread(target= task, args= (event, 1))
    t2 = Thread(target= task, args= (event, 2))

    t1.start()
    t2.start()

    print("Blocking the main thread for 2 seconds")
    sleep(2)
    event.set()


if __name__ == "__main__":
    main()


    