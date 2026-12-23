from threading import Thread, Event
from time import sleep

def task(event: Event) -> None:
    for i in range(6):
        print(f"Running #{i + 1}")
        sleep(1)
        if event.is_set():
            print("thread stopped prematurely...")
            break 
    else :
        print("thread stopped maturely")

def main() -> None:
    event = Event()

    thread = Thread(target= task, args= (event, ))

    thread.start()

    sleep(3)

    event.set()

if __name__ == "__main__":
    main()