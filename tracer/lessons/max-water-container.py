LESSON = {
    "problem": 'Each number is the height of a wall. Choose two walls so that the water held between them is as large as possible.',
    "example": 'heights = [1, 7, 2, 5, 4, 7, 3, 6]\nAnswer: 36 (walls of height 7 and 6, six apart: 6 × 6)',
    "hints": ['How do you calculate the water between two walls?', 'Start with the widest pair. To do better with less width, what must improve?', 'Move the pointer at the shorter wall inwards.'],
    "slow": 'Try every pair of walls: O(n²).',
    "insight": 'The water is limited by the shorter wall. Moving the taller one can never help, because the width shrinks and the limit stays. So always move the shorter one.',
    "time": 'O(n).',
    "memory": 'O(1).',
    "pattern": 'Two pointers, discarding the side that limits you.',
    "spot": 'You maximise something that depends on two ends and the distance between them.',
    "related": ['trapping-rain-water', 'two-integer-sum-ii', 'largest-rectangle-in-histogram'],
}

ARGS = [[1, 7, 2, 5, 4, 7, 3, 6]]
EXPECT = 36
VIEW = {"kind": {"heights": "bars"}, "ptr": {"heights": ["left", "right"]}, "win": {"heights": ["left", "right"]}}


class Solution:
    def maxArea(self, heights):
        left, right = 0, len(heights) - 1
        best = 0
        say("Begin with the two outermost walls, the widest choice.")
        while left < right:
            water = min(heights[left], heights[right]) * (right - left)
            best = max(best, water)
            say(f"Height {min(heights[left], heights[right])} × width {right - left} = {water}. Best so far: {best}.")
            if heights[left] <= heights[right]:
                say(f"The left wall ({heights[left]}) is the limit, so move it inwards.")
                left += 1
            else:
                say(f"The right wall ({heights[right]}) is the limit, so move it inwards.")
                right -= 1
        return best
