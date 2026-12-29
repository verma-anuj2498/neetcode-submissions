LESSON = {
    "problem": "Build a cache that holds a fixed number of keys. get(key) returns the value, or -1 if the key is missing. put(key, value) stores it. When the cache is over capacity, throw out the key that was used least recently. Both operations must take O(1) time.",
    "example": "capacity 2\nput(1, 1), put(2, 2)\nget(1) → 1, so key 2 is now the oldest\nput(3, 3) throws out key 2\nget(2) → -1",
    "hints": [
        "A dictionary finds a key instantly. What does it not tell you?",
        "You need an order from oldest to newest, where you can pull any item out of the middle and move it to the end. Which structure can do that without shifting everything?",
        "A doubly linked list, plus a dictionary from each key to its node. Add a dummy node at each end.",
    ],
    "slow": "Keep the keys in a plain list ordered by use. Finding a key and moving it to the end means searching and shifting, which is O(n) every time.",
    "insight": "The dictionary finds the node at once, and the node knows both neighbours, so removing it only rewires two pointers. The oldest is always right after the left dummy and the newest right before the right dummy.",
    "time": "O(1) for get and put.",
    "memory": "O(capacity).",
    "pattern": "Hash map for finding, doubly linked list for ordering.",
    "spot": "You need instant lookup and also an order that changes on every use.",
    "related": ["copy-linked-list-with-random-pointer", "time-based-key-value-store", "minimum-stack"],
}

ARGS = []
INPUT = "capacity 2: put(1, 1), put(2, 2), get(1), put(3, 3), get(2), get(3), get(1)"
EXPECT = [1, -1, 3, 1]
VIEW = {"hide": ["self.cache", "self.left", "self.right", "node", "lru"]}
MAKE = lambda: LRUCache(2)


def run(cache):
    cache.put(1, 1)
    cache.put(2, 2)
    out = [cache.get(1)]
    cache.put(3, 3)
    return out + [cache.get(2), cache.get(3), cache.get(1)]


def order(cache):
    keys, node = [], cache.left.next
    while node is not cache.right:
        keys.append(f"{node.key}:{node.val}")
        node = node.next
    return {"oldest → newest (key:value)": keys, "keys in dictionary": list(cache.cache)}


class Node:
    def __init__(self, key, val):
        self.key, self.val = key, val
        self.prev = self.next = None


class LRUCache:
    def __init__(self, capacity):
        self.cap = capacity
        self.cache = {}
        self.left, self.right = Node(0, 0), Node(0, 0)
        self.left.next, self.right.prev = self.right, self.left
        say(f"An empty cache with room for {capacity} keys. left and right are dummy ends.", **order(self))

    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def insert(self, node):
        node.prev = self.right.prev
        node.next = self.right
        self.right.prev.next = node
        self.right.prev = node

    def get(self, key):
        if key not in self.cache:
            say(f"get({key}): not in the dictionary, so return -1.", **order(self))
            return -1
        node = self.cache[key]
        self.remove(node)
        say(f"get({key}): found it. First unhook its node from the list.", **order(self))
        self.insert(node)
        say(f"Put it back at the newest end, because it was just used. Return {node.val}.", **order(self))
        return node.val

    def put(self, key, value):
        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key] = Node(key, value)
        self.insert(self.cache[key])
        say(f"put({key}, {value}): add a node at the newest end and note it in the dictionary.", **order(self))
        if len(self.cache) > self.cap:
            lru = self.left.next
            say(f"Too many keys. The one right after left is the least recently used: key {lru.key}.", **order(self))
            self.remove(lru)
            del self.cache[lru.key]
            say(f"Unhook it and delete key {lru.key} from the dictionary too.", **order(self))
