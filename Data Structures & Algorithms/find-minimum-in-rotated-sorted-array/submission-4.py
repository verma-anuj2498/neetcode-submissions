class Solution:
    def findMin(self, nums: List[int]) -> int:

        start = 0
        end = len(nums)-1
        if nums[start] < nums[end]:
            return nums[start]
        min_num = nums[0]
        while start <= end:
            # print(f'st: {start}, end: {end}')
            mid = (start + end)//2
            min_num = min(min_num, nums[mid])
            
            if nums[mid] >= nums[start] and nums[mid] > nums[end]:
                # print(f'num mid > num start')
                start = mid + 1
            else:
                # print(f'num mid <= num end')
                end = mid - 1
            # print(f'loop end start: {start}, end {end}')
            # print('*'*15)
        # print(min_num)
        return min_num

        