# A Python semaphore is a synchronization primitive that allows you to control access to a shared resource.
# Basically, a semaphore is a counter associated with a lock that limits the number of threads that can access
# a shared resource simultaneously.

import threading
import urllib.request

MAX_CONCURRENT_DOWNLOAD = 3

semaphore = threading.Semaphore(MAX_CONCURRENT_DOWNLOAD)

def download(url):
    with semaphore:
        print(f"downloading {url}")

        response = urllib.request.urlopen(url)

        data = response.read()

        print(f"finishing downloading {url}")

        return data 

def main():
    urls = [
            'https://www.ietf.org/rfc/rfc791.txt',
            'https://www.ietf.org/rfc/rfc792.txt',
            'https://www.ietf.org/rfc/rfc793.txt',
            'https://www.ietf.org/rfc/rfc794.txt',
            'https://www.ietf.org/rfc/rfc795.txt',
        ]

    # create threads for download and start 
    threads = []
    for url in urls:
        thread = threading.Thread(target= download, args= (url, ))
        threads.append(thread)
        thread.start()

    # wait for all threads to complete
    for thread in threads:
        thread.join()

if __name__ == "__main__":
    main()