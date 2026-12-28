class Solution:
    def search(self, nums: List[int], target: int) -> int:

        l = 0
        r = len(nums) - 1

        while l <= r:
            mid = (l+r)//2

            if nums[mid] == target:
                return mid

            if nums[l] <= nums[mid]:

                if nums[l] <= target < nums[mid]:
                    r = mid - 1
                else:
                    l = mid + 1
            else:
                if nums[mid] < target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid - 1
        return -1

        # if target == nums[0]:
        #     return 0
        # if target == nums[-1]:
        #     return len(nums)-1
        # l=0
        # r=len(nums)-1
        # pvt = nums[0]
        # mp = 0
        # while l<=r:

        #     m = (l+r)//2
        #     mp = m if pvt > nums[m] else mp
        #     pvt = min(pvt,nums[m])
        #     if nums[m] < nums[r]:
        #         r = m-1
        #     else:
        #         l = m+1
        # print(pvt, mp)

        # if target >= nums[mp] and target <= nums[-1]:
        #     l = mp
        #     r = len(nums) - 1
        #     print(f'target lies in right half: start {l}, end {r}')
        # elif nums[0]<=target and target <= nums[mp-1]:
        #     l=0
        #     r=mp-1
        #     print(f'target lies in left half: start {l}, end {r}')

        # found = False
        # while l <= r:
        #     m = (l+r)//2
        #     if nums[m] == target:
        #         # print(f'target found at: {m}')
        #         return m
        #     if nums[m]>target:
        #         r = m-1
        #     else:
        #         l = m+1
        # # print(m)
        # return m if found else -1
            

        