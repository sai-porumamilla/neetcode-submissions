class Node:
    # each note needs a key, val, prev, and next variable for a linked list
    def __init__(self, key: int = 0, val: int = 0):
        self.key =key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:

    #initialize the capacity and hash map for cache
    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}

        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head

        # need to make custom remove and insert functions for get() and put() to call 
    def _remove(self, node: Node) -> None:
        prev_node, next_node = node.prev, node.next
        prev_node.next = next_node
        next_node.prev = prev_node
        
    def _insert(self, node: Node) -> None:
        prev_node = self.tail.prev
        prev_node.next = node
        node.prev = prev_node
        node.next = self.tail
        self.tail.prev = node
        

    def get(self, key: int) -> int:
        # first check if the key exists
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self._remove(node)
        self._insert(node)
        return node.val
        

    def put(self, key: int, value: int) -> None:
        # check if the key exists
        if key in self.cache: 
            self._remove(self.cache[key])
        
        node = Node(key, value)
        self.cache[key] = node
        self._insert(node)

        if len(self.cache) > self.cap:
            lru = self.head.next
            self._remove(lru)
            del self.cache[lru.key]        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)