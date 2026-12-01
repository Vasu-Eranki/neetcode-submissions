class Node:
    def __init__(self,key,val):
        self.key = key 
        self.val = val 
        self.prev = None 
        self.next = None 
        self.freq = 1 
class LinkedList:
    def __init__(self):
        self.left = Node(0,0)
        self.right = Node(0,0)
        self.left.next = self.right 
        self.right.prev = self.left 
        self.size = 0
    def length(self):
        return self.size 
    def pushRight(self,node):
        prev_right = self.right.prev 
        node.next = self.right 
        self.right.prev = node
        node.prev = prev_right 
        prev_right.next = node 
        self.size+=1
    def pop(self,node):
        prev_node = node.prev 
        next_node = node.next 
        prev_node.next = next_node 
        next_node.prev = prev_node 
        node.next = None 
        node.prev = None 
        self.size-=1
    def popLeft(self):
        if self.size==0:
            return None 
        node = self.left.next 
        self.pop(node)
        return node

class LFUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity 
        self.min_freq = 0 
        self.hashmap = {}
        self.freq_to_key_mapping = defaultdict(LinkedList)

    def counter(self,node):
        count = node.freq 
        self.freq_to_key_mapping[count].pop(node)   
        if count==self.min_freq and self.freq_to_key_mapping[count].length()==0:
            self.min_freq+=1
        node.freq+=1
        self.freq_to_key_mapping[node.freq].pushRight(node)
        
    def get(self, key: int) -> int:
        if key not in self.hashmap:
            return -1
        node = self.hashmap[key]
        self.counter(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if self.capacity ==0:
            return 
        if key in self.hashmap:
            node = self.hashmap[key]
            node.val = value 
            self.counter(node)
            return 
        if len(self.hashmap)==self.capacity:
            node = self.freq_to_key_mapping[self.min_freq].popLeft()
            self.hashmap.pop(node.key)
        node = Node(key,value)
        self.hashmap[key]=node
        self.freq_to_key_mapping[1].pushRight(node)
        self.min_freq=1
        return

# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)