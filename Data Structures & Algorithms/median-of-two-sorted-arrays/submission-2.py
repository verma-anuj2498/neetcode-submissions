class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A = nums1
        B = nums2
        if len(B) < len(A):
            A,B = B,A  
        size_a = len(A)
        size_b = len(B)
        total = size_a + size_b
        half = total//2
        # print('half: ',half)
        l = 0
        r = size_a-1

        while True:
            i = (l+r) // 2
            j = half - i - 2
            # print('i,j',{i,j})

            a_left = A[i] if i >= 0 else float('-infinity')
            a_right = A[i+1] if (i+1) < size_a else float('infinity')
            b_left = B[j] if j >= 0 else float('-infinity')
            b_right = B[j+1] if (j+1) < size_b else float('infinity')

            # print({
            #     a_left,a_right,b_left,b_right
            # })
            if a_left <= b_right and b_left <= a_right:

                if total % 2:
                    return min(a_right, b_right)
                else:
                    return (max(a_left,b_left)+ min(a_right, b_right)) / 2
            elif a_left > b_right:
                r = i - 1
            else:
                l = i + 1