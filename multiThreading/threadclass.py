# Extend Python Thread Class
# # thread class 


import urllib.error
import urllib.request
from threading import Thread

import requests


# 1 . create a subclass of Thread
class HttpRequestThread(Thread):
    def __init__(self, url: str) -> None :
        super().__init__() 
        self.url = url

    def run(self) -> None :
        print(f"Checking {self.url}")
        try:
            response = urllib.request.urlopen(self.url)
            print(response.code)
        except urllib.error.HTTPError as e:
            print(e.code)
        except urllib.error.URLError as e:
          print(e.reason)


def main() -> None:
    urls = [
        'https://httpbin.org/status/200',
        'https://httpbin.org/status/400'
    ]
    # creating the threads
    threads = [HttpRequestThread(url) for url in urls]

    # starting the threads
    [thread.start() for thread in threads]
    
    # joining the threads
    [thread.join() for thread in threads]

if __name__ == "__main__":
    main()
            