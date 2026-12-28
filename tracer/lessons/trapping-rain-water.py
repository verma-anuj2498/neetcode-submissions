LESSON = {
    "problem": 'The numbers are the heights of blocks standing side by side. After rain, how many units of water stay trapped between them?',
    "example": 'height = [0, 2, 0, 3, 1, 0, 1, 3, 2, 1]\nAnswer: 9',
    "hints": ['How much water can sit on top of one single block?', 'It depends on the tallest block to its left and the tallest to its right. Which of the two matters?', 'Use two pointers and remember the tallest on each side. Always advance the side with the smaller maximum.'],
    "slow": 'For every block, scan left and right for the tallest walls: O(n²).',
    "insight": "Water above a block is the smaller of the two side maximums minus the block's height. On the side whose maximum is smaller, you already know that limit, so you can settle that block at once.",
    "time": 'O(n).',
    "memory": 'O(1).',
    "pattern": 'Two pointers with running maximums.',
    "spot": "Each position's answer depends on the biggest value on both sides.",
    "related": ['max-water-container', 'products-of-array-discluding-self', 'largest-rectangle-in-histogram'],
}

ARGS = [[0, 2, 0, 3, 1, 0, 1, 3, 2, 1]]
EXPECT = 9
VIEW = {"kind": {"height": "bars"}, "ptr": {"height": ["left", "right"]}}


class Solution:
    def trap(self, height):
        left, right = 0, len(height) - 1
        left_max, right_max = height[left], height[right]
        water = 0
        say("Track the tallest block seen from each side.")
        while left < right:
            if left_max < right_max:
                left += 1
                left_max = max(left_max, height[left])
                water += left_max - height[left]
                say(f"The left side is the limit. This block holds {left_max - height[left]}. Total: {water}.")
            else:
                right -= 1
                right_max = max(right_max, height[right])
                water += right_max - height[right]
                say(f"The right side is the limit. This block holds {right_max - height[right]}. Total: {water}.")
        return water
