from threading import Event, Thread
from urllib import request


def download_file(url, event):

    # download the file from URL
    print(f"Downloading the file from {url}...")
    file_name, _ = request.urlretrieve(url, "rfc793.txt")

    # file downloaded complete set the event
    event.set()

def process_file(event):
    print("waiting for file to downlaod...")
    event.wait() # wait for the event to be set

    # file has been downloaded , start processing file
    print("File downloaded complete. Starting the processing...")
    # count the number of words in file
    word_counts = 0
    with open("rfc793.txt", "r") as f:
        for line in f:
            words = line.split()
            word_counts += len(words)

    print(f"Number of words in file is:{word_counts}")
    print(event.is_set())
def main() -> None:

    # url to download file
    url = "https://www.ietf.org/rfc/rfc793.txt"

    # create an event
    event = Event()
    
    # create the download thread
    download_thread = Thread(target= download_file, args= (url, event))
    
    # start the downlaod thread
    download_thread.start()

    # create an processing thread
    process_thread = Thread(target= process_file, args= (event, ))

    # start the process_thread
    process_thread.start()

    # wait for both threads to complete
    download_thread.join()
    process_thread.join()

    print("main thread completed...")
    
    

if __name__ == "__main__":
    main()