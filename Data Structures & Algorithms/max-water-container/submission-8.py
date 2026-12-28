class Solution:
    def maxArea(self, heights: List[int]) -> int:

        s = len(heights)
        l = 0
        r = s - 1
        b = 0
        # while r - l >= 1:
        while r > l:
            # h = min(heights[l], heights[r])
            # br = r - l
            area = (min(heights[l], heights[r])) * (r - l)
            b = max(b, area)
            if heights[l] <= heights[r]:
                l += 1
            elif heights[r] < heights[l]:
                r -= 1
        return b
            


        