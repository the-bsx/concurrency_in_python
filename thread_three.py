# returning the value from the child thread to main thread

import urllib.error
import urllib.request
from threading import Thread


class HTTPRequestThread(Thread):
    def __init__(self, url: str) -> None:
        super().__init__()
        self.url = url
        self.reason = None 
        self.status_code = None 

    def run(self) -> None:
        try:
            response = urllib.request.urlopen(self.url)
            self.status_code = response.code
        except urllib.error.HTTPError as e:
            self.status_code = e.code 
        except urllib.error.URLError as e:
            self.reason = e.reason

def main() -> None:
    urls = [
        'https://httpbin.org/status/200',
        'https://httpbin.org/status/400'
    ]

    
    # create a new threads
    threads = [HTTPRequestThread(url) for url in urls]
    
    # start the threads
    [thread.start() for thread in threads]
    
    # join the threads
    [thread.join() for thread in threads]

    # display the urls with HTTP status codes
    [print(f"{thread.url}: {thread.status_code}") for thread in threads]
if __name__ == "__main__":
    main()