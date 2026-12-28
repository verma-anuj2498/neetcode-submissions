LESSON = {
    "problem": "You get a partly filled 9 × 9 Sudoku board. Answer True if no digit repeats in any row, any column or any 3 × 3 box. Empty cells are ignored, and you do not have to solve the puzzle.",
    "example": "If two 8s sit in the same 3 × 3 box, the answer is False,\neven when they are in different rows and columns.",
    "hints": [
        "Each filled cell has to obey three rules. Which three?",
        "For each row, column and box, what do you need to remember?",
        "Keep a set for every row, column and box. The box number is (row // 3) * 3 + column // 3.",
    ],
    "slow": "Check all rows, then all columns, then all boxes separately, comparing digits pair by pair. It works, but reads the board several times.",
    "insight": "Visit each cell once and ask three questions: is this digit already in its row, its column or its box? Sets answer all three instantly.",
    "time": "O(1) for a fixed 9 × 9 board: there are always 81 cells.",
    "memory": "O(1): at most 27 small sets.",
    "pattern": "Track several constraints at once with one set per group.",
    "spot": "Items belong to more than one group, and each group must not have repeats.",
    "related": ["duplicate-integer", "anagram-groups", "search-2d-matrix"],
}

BOARD = [list(r) for r in ["53..7....", "6..195...", ".98....6.", ".........", ".........",
                           ".........", ".........", ".........", "........."]]
BOARD[2][0] = "5"  # repeats the 5 of the top-left box
ARGS = [BOARD]
INPUT = "the board shown, with a repeated 5 in the top-left box"
EXPECT = False
VIEW = {"cursor": {"board": ["r", "c"]}, "hide": []}


class Solution:
    def isValidSudoku(self, board):
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set)
        say("Keep one set for each row, column and box. All start empty.")
        for r in range(9):
            for c in range(9):
                digit = board[r][c]
                if digit == ".":
                    continue
                box = (r // 3) * 3 + c // 3
                if digit in rows[r] or digit in cols[c] or digit in boxes[box]:
                    say(f"{digit} at row {r}, column {c} is already in " + ("its row" if digit in rows[r] else "its column" if digit in cols[c] else f"box {box}") + ". The board is not valid.")
                    return False
                rows[r].add(digit)
                cols[c].add(digit)
                boxes[box].add(digit)
                say(f"{digit} at row {r}, column {c} is new to its row, column and box {box}. Remember it in all three.")
        return True
