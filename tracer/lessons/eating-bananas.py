LESSON = {
    "problem": 'There are piles of bananas and h hours. Each hour you eat up to k bananas from one pile. What is the smallest k that finishes every pile in time?',
    "example": 'piles = [1, 4, 3, 2], h = 9\nAnswer: 2',
    "hints": ['What is the slowest and the fastest speed worth trying?', 'If a speed is fast enough, are all faster speeds fine too?', 'Binary search the speed, from 1 to the biggest pile.'],
    "slow": 'Try speed 1, then 2, then 3 and so on until one fits. Slow when piles are huge.',
    "insight": 'Speeds flip once from too slow to fast enough. Binary search finds that flip point without trying every speed.',
    "time": 'O(n log m), where m is the biggest pile.',
    "memory": 'O(1).',
    "pattern": 'Binary search on the answer.',
    "spot": 'The smallest value that works, where bigger values also work.',
    "related": ['binary-search', 'search-2d-matrix', 'median-of-two-sorted-arrays'],
}

ARGS = [[1, 4, 3, 2], 9]
EXPECT = 2
VIEW = {"ptr": {"piles": []}}


class Solution:
    def minEatingSpeed(self, piles, h):
        low, high = 1, max(piles)
        best = high
        say(f"The speed is somewhere between {low} and {high}.")
        while low <= high:
            speed = (low + high) // 2
            hours = sum((pile + speed - 1) // speed for pile in piles)
            say(f"At speed {speed} it takes {hours} hours. We have {h}.")
            if hours <= h:
                best = speed
                high = speed - 1
                say(f"Fast enough. Remember {speed} and try slower.")
            else:
                low = speed + 1
                say("Too slow. Try faster.")
        return best
