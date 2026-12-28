LESSON = {
    "problem": 'Bars of different heights stand side by side, each one unit wide. Find the area of the largest rectangle that fits inside them.',
    "example": 'heights = [7, 1, 7, 2, 2, 4]\nAnswer: 8 (height 2 across four bars)',
    "hints": ['For a rectangle as tall as one bar, how far can it stretch?', 'A rectangle can no longer grow once a shorter bar appears.', 'Keep a stack of rising bars with their start positions; a shorter bar closes the taller ones.'],
    "slow": 'Try every pair of edges and find the shortest bar between them: O(n²).',
    "insight": 'While bars rise, every rectangle can still grow. A shorter bar ends the taller ones, so measure them then. The new bar inherits their starting point.',
    "time": 'O(n).',
    "memory": 'O(n).',
    "pattern": 'Monotonic stack.',
    "spot": 'How far each value extends before meeting a smaller one.',
    "related": ['daily-temperatures', 'max-water-container', 'trapping-rain-water'],
}

ARGS = [[7, 1, 7, 2, 2, 4]]
EXPECT = 8
VIEW = {"kind": {"heights": "bars", "stack": "stack"}, "ptr": {"heights": ["i", "start"]}}


class Solution:
    def largestRectangleArea(self, heights):
        stack = []
        best = 0
        say("The stack holds (start, height) for rectangles that can still grow.")
        for i, height in enumerate(heights + [0]):
            start = i
            while stack and stack[-1][1] > height:
                start, tall = stack.pop()
                best = max(best, tall * (i - start))
                say(f"Height {tall} cannot continue: area {tall} × {i - start} = {tall * (i - start)}. Best: {best}.")
            stack.append((start, height))
            say(f"A rectangle of height {height} can start at position {start}.")
        return best
