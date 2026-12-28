class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        size = len(heights)+1
        st = []
        max_area = 0
        heights.append(0)
        # print(heights)
        for i in range(size):
            # print(f'i: {i}')
            start = i
            # print(f'current height: {i} - {heights[i]}')

            # if st:
            #     st_top_start, st_top_ht = st[-1]
            # while st and heights[i] < st_top_ht:
            while st and heights[i] < st[-1][1]:
                st_top_start, st_top_ht = st[-1]
                # print(f'current height {heights[i]} less than stack top height {st_top_ht}')
                # print(f'top height: {st_top_ht}')
                area = st_top_ht * (i-st_top_start)
                # print(f'area: {area}')
                max_area = max(area, max_area)
                # print(f'max_area: {max_area}')
                start = st_top_start
                # print(f'start: {start}')
                st.pop()
                # print(f'top element popped: now stack {st}')
            st.append((start,heights[i]))
            # print(f'added {start}-{heights[i]} to stack, st: {st}')
            # print('*'*15)
        print(max_area)
        return max_area


        