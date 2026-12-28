LESSON = {
    "problem": 'A window of size k slides along the list one step at a time. Report the largest number in the window at every position.',
    "example": 'numbers = [1, 2, 1, 0, 4, 2, 6], k = 3\nAnswer: [2, 2, 4, 4, 6]',
    "hints": ['When a big number arrives, can the smaller ones before it ever be the maximum again?', 'Keep only the numbers that still have a chance, in decreasing order.', 'Store positions in a double-ended queue: drop smaller ones from the back and expired ones from the front.'],
    "slow": 'Scan all k numbers for every window: O(n × k).',
    "insight": 'A number that is smaller than a newer one is useless, because it leaves the window first. Throw it away, and the front of the queue is always the maximum.',
    "time": 'O(n): each position enters and leaves the queue once.',
    "memory": 'O(k).',
    "pattern": 'Monotonic queue.',
    "spot": 'The maximum or minimum of every window.',
    "related": ['daily-temperatures', 'minimum-window-with-characters', 'minimum-stack'],
}

ARGS = [[1, 2, 1, 0, 4, 2, 6], 3]
EXPECT = [2, 2, 4, 4, 6]
VIEW = {"ptr": {"nums": ["right"]}}


class Solution:
    def maxSlidingWindow(self, nums, k):
        queue = deque()
        result = []
        say("The queue holds positions whose numbers could still become a maximum.")
        for right in range(len(nums)):
            while queue and nums[queue[-1]] < nums[right]:
                say(f"{nums[queue[-1]]} is smaller than the new {nums[right]}, so it can never win. Remove it.")
                queue.pop()
            queue.append(right)
            if queue[0] <= right - k:
                say("The front position has left the window. Remove it.")
                queue.popleft()
            say(f"Add position {right}.")
            if right >= k - 1:
                result.append(nums[queue[0]])
                say(f"The window is full. Its maximum is at the front: {nums[queue[0]]}.")
        return result
