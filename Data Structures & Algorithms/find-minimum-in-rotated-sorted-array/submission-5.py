class Solution:
    def findMin(self, nums: List[int]) -> int:

        l=0
        r=len(nums)-1
        pvt = nums[0]
        while l<=r:

            m = (l+r)//2
            pvt = min(pvt,nums[m])
            if nums[m] < nums[r]:
                r = m-1
            else:
                l = m+1
        print(pvt)
        return pvt
        # start = 0
        # end = len(nums)-1
        # if nums[start] < nums[end]:
        #     return nums[start]
        # min_num = nums[0]
        # while start <= end:
        #     mid = (start + end)//2
        #     min_num = min(min_num, nums[mid])
            
        #     if nums[mid] >= nums[start] and nums[mid] > nums[end]:
        #         start = mid + 1
        #     else:
        #         end = mid - 1
        # return min_num

        