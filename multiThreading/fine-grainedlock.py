
import threading
from time import sleep

# # we need to add lock to two different resources 
# # one lock for data to be shared between threads such as fetching the user from database 
# # and another lock to lock the key_lock dictionary so that there wont be different locks for each user

def fetch_From_Database(user_id):
    print(f"DB: fetching user {user_id}")
    sleep(2)
    return f"user-{user_id}"

class UserCache:
    def __init__(self):
        self.cache = {}
        self.key_locks = {} # map each user id to a seperate Lock object
        self.key_lock_locks = threading.Lock() # protec the key_locks dictionary itself

    def get_lock_for_key(self, key):
        with self.key_lock_locks: # Safely access the dictionary that stores our locks.
            if key not in self.key_locks: # If this key does not have a lock yet,create one.
                self.key_locks[key] = threading.Lock()

            # return the lock that belongs to this key
            return self.key_locks[key]

    def get_user(self, user_id):
    
            key_lock = self.get_lock_for_key(user_id)
            
            with key_lock:# Only requests for the SAME key block each other.
                if user_id in self.cache:
                    print(f"{threading.current_thread().name}: CACHE HIT")
                    return self.cache[user_id]
                print(f"{threading.current_thread().name}: CACHE MISS")
                user = fetch_From_Database(user_id)
                self.cache[user_id] = user
                return user