class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        m = len(matrix)
        n = len(matrix[0])

        for i in range(m):
            if target >= matrix[i][0] and target <= matrix[i][-1]:
                # print(f'target lies in row: {i}')
                lst = matrix[i]
                # print('lst:',lst)
                start = 0
                end = len(lst)-1
                while start <= end:
                    mid = (start+end)//2
                    if lst[mid] == target:
                        return True
                    if target > lst[mid]:
                        start = mid +1
                    else:
                        end = mid -1
        return False
                    
        