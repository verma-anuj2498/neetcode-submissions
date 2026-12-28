class Solution:
    def maxArea(self, heights: List[int]) -> int:

        s = len(heights)
        l = 0
        r = s - 1
        b = 0
        while r - l >= 1:
            h = min(heights[l], heights[r])
            br = r - l
            area = h * br
            b = max(b, area)
            if heights[l] <= heights[r]:
                l += 1
            elif heights[r] < heights[l]:
                r -= 1
        return b
            


        