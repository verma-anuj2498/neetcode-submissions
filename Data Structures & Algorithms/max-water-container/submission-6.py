class Solution:
    def maxArea(self, heights: List[int]) -> int:

        size = len(heights)
        left = 0
        right = size - 1
        best = 0
        while right - left >= 1:

            height = min(heights[left], heights[right])
            breadth = right - left
            area = height * breadth
            best = max(best, area)

            if heights[left] <= heights[right]:
                left += 1
            elif heights[right] < heights[left]:
                right -= 1
        return best
            


        