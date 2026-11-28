class ListNode:

    def __init__(self, key=-1, val=-1):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.head = ListNode()
        self.tail = ListNode()
        self.head.next = self.tail
        self.tail.prev = self.head
        self.cache = {}

    def get(self, key: int) -> int:
        if not key in self.cache:
            return -1
        node = self.cache[key]
        self._remove(node)
        self._moveToHead(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key not in self.cache:
            self.cache[key] = ListNode(key, value)
            
        node = self.cache[key]
        node.val = value
        self._remove(node)
        self._moveToHead(node)

        if len(self.cache) > self.capacity:
            del(self.cache[self.tail.prev.key])
            self._remove(self.tail.prev)
        
    def _remove(self, node):
        if not node.next and not node.prev:
            return
        node.prev.next = node.next
        node.next.prev = node.prev

    def _moveToHead(self, node):
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev, self.head.next = node, node




        
