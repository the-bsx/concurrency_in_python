# # thread class 


import urllib.error
import urllib.request
from threading import Thread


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
        'https://dummyjson.com/http/200',
        'https://dummyjson.com/http/400'
    ]
    threads = [HttpRequestThread(url) for url in urls]
    [thread.start() for thread in threads]
    [thread.join() for thread in threads]

if __name__ == "__main__":
    main()
            