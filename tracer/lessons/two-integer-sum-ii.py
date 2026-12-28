LESSON = {
    "problem": 'The numbers are sorted from smallest to largest. Find the two that add up to the target and return their positions, counting from 1. Use only a tiny amount of extra memory.',
    "example": 'numbers = [1, 2, 3, 4, 6, 9], target = 7\nAnswer: [1, 5], because 1 + 6 = 7',
    "hints": ['The list is sorted. What happens to a sum if you swap in a bigger number?', 'Start with the smallest and the largest. If their sum is too big, which one should change?', 'Too big: move the right pointer left. Too small: move the left pointer right.'],
    "slow": 'Try every pair. It ignores the sorting and takes O(n²) time.',
    "insight": 'Start at both ends. A sum that is too big can only be fixed with a smaller right number, and one that is too small with a bigger left number. Each step rules out one number for good.',
    "time": 'O(n): the pointers only move towards each other.',
    "memory": 'O(1).',
    "pattern": 'Two pointers on sorted data.',
    "spot": 'A sorted list and a question about a pair.',
    "related": ['two-integer-sum', 'three-integer-sum', 'max-water-container'],
}

ARGS = [[1, 2, 3, 4, 6, 9], 7]
EXPECT = [1, 5]
VIEW = {"ptr": {"numbers": ["left", "right"]}, "win": {"numbers": ["left", "right"]}}


class Solution:
    def twoSum(self, numbers, target):
        left, right = 0, len(numbers) - 1
        say(f"Start with the smallest and largest numbers. We want {target}.")
        while left < right:
            total = numbers[left] + numbers[right]
            say(f"{numbers[left]} + {numbers[right]} = {total}.")
            if total == target:
                say(f"That is the target. Counting from 1, the positions are {left + 1} and {right + 1}.")
                return [left + 1, right + 1]
            if total > target:
                say(f"Too big. {numbers[right]} cannot work with anything left, so drop it.")
                right -= 1
            else:
                say(f"Too small. {numbers[left]} cannot work with anything left, so drop it.")
                left += 1
