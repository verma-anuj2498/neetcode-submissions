class Solution:
    def search(self, nums: List[int], target: int) -> int:
        start = 0
        end = len(nums)-1
        mid = (start + end)//2
        if nums[mid] == target:
            return mid
        if nums[start] == target:
            return start
        if nums[end] == target:
            return end
        while end-start>1:
            if nums[mid] == target:
                return mid
            if nums[mid] > target:
                end = mid
            elif nums[mid] < target:
                start = mid
            mid = (start + end)//2
        return -1