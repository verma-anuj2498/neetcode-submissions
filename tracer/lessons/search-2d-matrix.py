LESSON = {
    "problem": 'A grid is sorted: every row goes up from left to right, and each row starts above the end of the previous row. Is the target in the grid?',
    "example": 'grid = [[1, 2, 4, 8], [10, 11, 12, 13], [14, 20, 30, 40]], target = 13\nAnswer: True',
    "hints": ['Read the rows one after another. What do you notice?', 'It is one long sorted list, folded.', 'Binary search positions 0 to rows × columns - 1, turning each into a row and column.'],
    "slow": 'Check every cell: O(rows × columns).',
    "insight": 'Treat the grid as one sorted list. Position p is row p // width, column p % width, so ordinary binary search works.',
    "time": 'O(log(rows × columns)).',
    "memory": 'O(1).',
    "pattern": 'Binary search on a flattened grid.',
    "spot": 'A grid that is sorted end to end.',
    "related": ['binary-search', 'find-target-in-rotated-sorted-array', 'eating-bananas'],
}

ARGS = [[[1, 2, 4, 8], [10, 11, 12, 13], [14, 20, 30, 40]], 13]
EXPECT = True
VIEW = {"cursor": {"matrix": ["row", "col"]}}


class Solution:
    def searchMatrix(self, matrix, target):
        width = len(matrix[0])
        low, high = 0, len(matrix) * width - 1
        say("Think of the grid as one sorted list, row after row.")
        while low <= high:
            mid = (low + high) // 2
            row, col = mid // width, mid % width
            say(f"Position {mid} is row {row}, column {col}: {matrix[row][col]}.")
            if matrix[row][col] == target:
                say("Found the target.")
                return True
            if matrix[row][col] < target:
                low = mid + 1
                say("Too small, so keep only what comes after.")
            else:
                high = mid - 1
                say("Too big, so keep only what comes before.")
        return False
