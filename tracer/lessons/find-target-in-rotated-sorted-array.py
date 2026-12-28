LESSON = {
    "problem": 'A sorted list was rotated. Find the position of the target quickly, or return -1.',
    "example": 'numbers = [3, 4, 5, 6, 1, 2], target = 1\nAnswer: 4',
    "hints": ['After cutting at the middle, what can you say about the two halves?', 'At least one half is always properly sorted.', 'Check whether the target lies inside the sorted half; if so go there, otherwise go to the other.'],
    "slow": 'Look at every number: O(n).',
    "insight": 'One half is always in order, and for an ordered half it is easy to tell whether the target is inside it.',
    "time": 'O(log n).',
    "memory": 'O(1).',
    "pattern": 'Binary search, choosing the sorted half.',
    "spot": 'Searching data that is sorted but shifted.',
    "related": ['find-minimum-in-rotated-sorted-array', 'binary-search', 'time-based-key-value-store'],
}

ARGS = [[3, 4, 5, 6, 1, 2], 1]
EXPECT = 4
VIEW = {"ptr": {"nums": ["left", "mid", "right"]}, "win": {"nums": ["left", "right"]}}


class Solution:
    def search(self, nums, target):
        left, right = 0, len(nums) - 1
        say(f"Looking for {target}.")
        while left <= right:
            mid = (left + right) // 2
            say(f"The middle holds {nums[mid]}.")
            if nums[mid] == target:
                say(f"Found it at position {mid}.")
                return mid
            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                    say("The left half is sorted and contains the target's range. Go left.")
                else:
                    left = mid + 1
                    say("The left half is sorted but cannot hold the target. Go right.")
            elif nums[mid] < target <= nums[right]:
                left = mid + 1
                say("The right half is sorted and contains the target's range. Go right.")
            else:
                right = mid - 1
                say("The right half is sorted but cannot hold the target. Go left.")
        return -1
