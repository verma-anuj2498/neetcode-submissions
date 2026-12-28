class Solution:
    def trap(self, height: List[int]) -> int:
        size = len(height)
        # left = 0
        # right = size-1

        lt = [0] * size
        rt = [0] * size
        
        lt[0] = 0
        for i in range(1, size):
            lt[i] = max(height[i-1], lt[i-1])
        
        rt[size-1] = height[size-1]
        for i in range(size-2, -1, -1):
            rt[i] = max(height[i+1], rt[i+1])
        
        min_arr = []
        for i in range(size):
            min_arr.append(min(lt[i], rt[i]))


        sum = 0
        for i in range(size):
            sum = sum + (max((min_arr[i]-height[i]), 0))
        return sum