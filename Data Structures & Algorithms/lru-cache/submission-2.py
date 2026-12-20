import time
# we need a way to keep track of least recently used without iterating over the entire cache

class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.capacity = capacity

    def get(self, key: int) -> int:
        
        value = self.cache.get(key, False)
        if value:
            self.cache[key]["t"] = time.time()
            return value["val"]
        else:
            return -1
        
    def put(self, key: int, value: int) -> None:
        # print(f"capacity = {self.capacity}, len = {len(self.cache)}")
        if len(self.cache) < self.capacity: 
            # just insert/ update
            self.cache[key] = {
                "val" : value,
                "t" : time.time()
            }
        elif len(self.cache) == self.capacity and key in self.cache:
            # update op
            self.cache[key] = {
                "val" : value,
                "t" : time.time()
            }
        else:
            # evict LRU, then insert
            least_i = None
            for i in self.cache:
                if least_i == None:
                    least_i = i
                elif self.cache[i]["t"] < self.cache[least_i]["t"]:
                    least_i = i
                else:
                    continue
            # pop least_i
            # print(f"least_i = {least_i}")
            self.cache.pop(least_i)

            # print(f"{self.cache}")

            self.cache[key] = {
                "val" : value,
                "t" : time.time()
            }
        

