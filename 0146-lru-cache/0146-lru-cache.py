class ListNode:
    def __init__(self,key,value):
        self.key = key
        self.val = value
        self.prev = None
        self.next = None
class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.hashmap = {}
        self.head = ListNode(-1,-1)
        self.tail = ListNode(-1,-1)
        self.head.next = self.tail
        self.tail.prev = self.head
    def deletefromend(self,node):
        before = node.prev
        nextnode = node.next
        before.next = nextnode
        nextnode.prev = before
    def insertfromfront(self,node):
        temp = self.head.next
        node.next = temp
        temp.prev = node
        self.head.next = node
        node.prev = self.head
    def get(self, key: int) -> int:
        if key not in self.hashmap:
            return -1
        node = self.hashmap[key]
        self.deletefromend(node)
        self.insertfromfront(node)
        return node.val
    def put(self, key: int, value: int) -> None:
        if key in self.hashmap:
            node = self.hashmap[key]
            node.val = value
            self.hashmap[key] = node
            self.deletefromend(node)
            self.insertfromfront(node)
            
        else:
            if len(self.hashmap)>=self.capacity:
                node = self.tail.prev
                self.deletefromend(node)
                del self.hashmap[node.key]
            node = ListNode(key,value)
            self.hashmap[key] = node
            self.insertfromfront(node)

# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)