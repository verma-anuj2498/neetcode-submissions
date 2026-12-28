LESSON = {
    "problem": 'Store values under a key, each with a time. A lookup gives a key and a time, and wants the newest value set at or before that time.',
    "example": 'set("foo", "bar", 1)\nset("foo", "bar2", 4)\nget("foo", 3) → "bar"\nget("foo", 5) → "bar2"',
    "hints": ['Times for a key only ever increase. What does that tell you about the stored list?', 'It is already sorted.', 'Binary search for the last time that is not after the one asked.'],
    "slow": "Walk the key's whole history on every lookup: O(n).",
    "insight": 'The history is sorted by time, so binary search can find the latest entry that is not too new.',
    "time": 'O(1) to set, O(log n) to get.',
    "memory": 'O(n).',
    "pattern": 'Binary search for the last value that fits.',
    "spot": 'Sorted history and a question about a moment.',
    "related": ['binary-search', 'search-2d-matrix', 'minimum-stack'],
}

INPUT = 'set("foo","bar",1), set("foo","bar2",4), set("foo","bar3",7), get("foo",5)'
EXPECT = "bar2"
VIEW = {"ptr": {"history": ["left", "mid", "right"]}}


def run(store):
    store.set("foo", "bar", 1)
    store.set("foo", "bar2", 4)
    store.set("foo", "bar3", 7)
    return store.get("foo", 5)


class TimeMap:
    def __init__(self):
        self.data = {}

    def set(self, key, value, timestamp):
        self.data.setdefault(key, []).append([value, timestamp])
        say(f"Store \"{value}\" at time {timestamp}.")

    def get(self, key, timestamp):
        history = self.data.get(key, [])
        left, right, result = 0, len(history) - 1, ""
        say(f"We want the newest value at or before time {timestamp}.")
        while left <= right:
            mid = (left + right) // 2
            if history[mid][1] <= timestamp:
                result = history[mid][0]
                say(f"Time {history[mid][1]} is allowed. Remember \"{result}\" and look for something newer.")
                left = mid + 1
            else:
                say(f"Time {history[mid][1]} is too new. Look earlier.")
                right = mid - 1
        return result
