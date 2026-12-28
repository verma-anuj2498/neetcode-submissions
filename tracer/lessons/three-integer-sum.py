LESSON = {
    "problem": 'Find every group of three numbers in the list that adds up to zero. Each group must be listed only once.',
    "example": 'numbers = [-1, 0, 1, 2, -1, -4]\nAnswer: [[-1, -1, 2], [-1, 0, 1]]',
    "hints": ['If you fix one number, what is left to find?', 'Finding a pair with a given sum is easy when the list is sorted.', 'Sort, fix each number in turn, run two pointers on the rest, and skip repeated values.'],
    "slow": 'Try all triples. That is O(n³), and you still have to remove duplicates.',
    "insight": 'Sort first. Then each fixed number turns the problem into Two Sum II, and equal values sit next to each other, so duplicates are easy to skip.',
    "time": 'O(n²): one two-pointer sweep for each number.',
    "memory": 'O(1) apart from sorting and the answer.',
    "pattern": 'Fix one, then two pointers.',
    "spot": 'Triples or larger groups with a target sum.',
    "related": ['two-integer-sum-ii', 'two-integer-sum', 'max-water-container'],
}

ARGS = [[-1, 0, 1, 2, -1, -4]]
EXPECT = [[-1, -1, 2], [-1, 0, 1]]
VIEW = {"ptr": {"nums": ["i", "left", "right"]}}


class Solution:
    def threeSum(self, nums):
        nums.sort()
        answer = []
        say("Sort the numbers first.")
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                say(f"{nums[i]} was already used as the first number. Skip it.")
                continue
            left, right = i + 1, len(nums) - 1
            say(f"Fix {nums[i]}. Now find pairs to its right that add up to {-nums[i]}.")
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                if total > 0:
                    say(f"{nums[i]} + {nums[left]} + {nums[right]} = {total}, too big. Move right inwards.")
                    right -= 1
                elif total < 0:
                    say(f"{nums[i]} + {nums[left]} + {nums[right]} = {total}, too small. Move left inwards.")
                    left += 1
                else:
                    answer.append([nums[i], nums[left], nums[right]])
                    say(f"{nums[i]} + {nums[left]} + {nums[right]} = 0. Keep this triple.")
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
        return answer
