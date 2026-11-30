class LFUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity 
        self.hashmap = collections.defaultdict(OrderedDict)

    def get(self, key: int) -> int:
        if key in self.hashmap:
            old_val,freq = self.hashmap[key]
            del self.hashmap[key]
            self.hashmap[key]=(old_val,freq+1)
            return old_val
        return -1

    def put(self, key: int, value: int) -> None:
        if len(self.hashmap)>(self.capacity-1):
            self.evict()
        if key in self.hashmap:
            old_val,freq = self.hashmap[key]
            del self.hashmap[key]
            self.hashmap[key]=(value,freq+1)
        else:
            self.hashmap[key]=(value,1)

    def evict(self):
        print(self.hashmap)
        min_key_val = min(list(self.hashmap.items()),key=lambda x:x[1][1])
        print(min_key_val)
        key,val = min_key_val 
        del self.hashmap[key]
        return
        
        


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)