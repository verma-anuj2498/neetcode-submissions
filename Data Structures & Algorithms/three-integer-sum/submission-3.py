class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        size = len(nums)
        nums.sort()
        ans = []
        for i in range(size):
            if i > 0 and nums[i] == nums[i-1]:
                continue;
                

            left = i+1
            right = size - 1
            lst = []
            while left < right:
                sum = nums[i] + nums[left] + nums[right]
                if sum > 0:
                    right -= 1
                if sum < 0:
                    left += 1
                if sum == 0:
                    if [nums[i], nums[left], nums[right]] not in ans:
                        ans.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
        return ans




