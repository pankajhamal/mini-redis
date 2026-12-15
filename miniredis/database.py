import time

class MiniRedis:
    def __init__(self):
        self.storage = {}
        self.expiry = {}

    def set(self, key, value):
        self.storage[key]=value
        return "OK"

    def get(self, key):
        if key in self.expiry and time.time() >= self.expiry[key]:
                del self.storage[key]
                del self.expiry[key]
                return None
            
        return self.storage.get(key)

    def delete(self, *keys):
        deleted = 0 

        for key in keys:
            if key in self.storage:
                del self.storage[key]
                deleted += 1

        return deleted

    # exits can accept multiple keys --> return 0,1,2 based on number of keys that exists 
    def exists(self, *keys):
        count = 0
        for key in keys:
            if key in self.storage:
                count += 1
        return count

    def incr(self, key):
        value = self.storage.get(key, "0")

        try:
            number = int(value)
        except ValueError:
            raise ValueError("ERR value is not integer")

        number += 1 
        self.storage[key]= str(number)

        return number

    def decr(self, key):
        value = self.storage.get(key, "0")

        try:
            number = int(value)
        except ValueError:
            raise ValueError("ERR value is not an integer")

        number -= 1
        self.storage[key] = str(number)

        return number

    def append(self, key, value):
       existing_value = self.storage.get(key, "")

       new_value = existing_value + value
       self.storage[key] = new_value

       return len(new_value)

    def expire(self, key, seconds):
        if key not in self.storage:
            return 0
        self.expiry[key] = time.time() + seconds
        return 1
    
    def ttl(self, key):
        if key not in self.storage:
            return -2
        if key not in self.expiry:
            return -1
        remaining = self.expiry[key] - time.time()
        if remaining <= 0:
            del self.storage[key]
            del self.expiry[key]
            return -2
        return int(remaining)