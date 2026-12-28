class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ans = {}

        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in ans:
                return [i, ans[diff]] if i < ans[diff] else [ans[diff], i]
            ans[nums[i]] = i
        return [0,0]