class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        size = len(nums)
        nums.sort()
        ans = []
        # print(f'nums: {nums}, size: {size}')
        # -2 0 0 2 2
        for i in range(size):
            if i > 0 and nums[i] == nums[i-1]:
                continue;
                

            left = i+1
            # if left > 2 and nums[left] == nums[left - 1]:
            #     left += 1
            right = size - 1
            # if right < size-2 and nums[right] == nums[right+1]:
            #     right -= 1
            lst = []
            while left < right:
                sum = nums[i] + nums[left] + nums[right]
                if sum > 0:
                    right -= 1
                if sum < 0:
                    left += 1
                if sum == 0:
                    # lst.append([nums[i], nums[left], nums[right]])
                    if [nums[i], nums[left], nums[right]] not in ans:
                        ans.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
            # if len(lst) > 0:
            #     ans.append(lst)
            # print(f'lst: ', lst)
        # print('ans: ', ans)
        return ans




