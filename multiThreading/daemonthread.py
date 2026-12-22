import time
from threading import Thread


def show_timer():
    count = 0
    while True:
        count += 1
        time.sleep(1)
        print(f"Has been waiting for {count} seconds...")

t = Thread(target = show_timer, daemon= True)
t.start()

answer = input("Do you want to quit?")