LESSON = {
    "problem": 'Build a stack with push, pop and top, plus getMin, which returns the smallest value in it. All four must be instant.',
    "example": 'push 1, push 2, push 0\ngetMin → 0\npop\ntop → 2\ngetMin → 1',
    "hints": ['Finding the minimum by searching is too slow. What could you record in advance?', 'After a pop, the old minimum must come back.', 'Keep a second stack holding the minimum at each height.'],
    "slow": 'Search the whole stack every time getMin is called: O(n).',
    "insight": 'Store, alongside every value, the minimum at the moment it was pushed. Popping removes both, so the previous minimum reappears by itself.',
    "time": 'O(1) for every operation.',
    "memory": 'O(n).',
    "pattern": 'A helper stack that records history.',
    "spot": 'You need the best-so-far while also undoing.',
    "related": ['validate-parentheses', 'sliding-window-maximum', 'time-based-key-value-store'],
}

INPUT = "push 1, push 2, push 0, getMin, pop, top, getMin"
EXPECT = [0, 2, 1]
VIEW = {"kind": {"self.items": "stack", "self.minimums": "stack"}}


def run(stack):
    for value in (1, 2, 0):
        stack.push(value)
    first = stack.getMin()
    stack.pop()
    return [first, stack.top(), stack.getMin()]


class MinStack:
    def __init__(self):
        self.items = []
        self.minimums = []

    def push(self, val):
        self.items.append(val)
        self.minimums.append(min(val, self.minimums[-1]) if self.minimums else val)
        say(f"Push {val}. The minimum at this height is {self.minimums[-1]}.")

    def pop(self):
        self.items.pop()
        self.minimums.pop()
        say("Pop from both stacks. The earlier minimum is on top again.")

    def top(self):
        say(f"top() reads the last value: {self.items[-1]}.")
        return self.items[-1]

    def getMin(self):
        say(f"getMin() reads the top of the second stack: {self.minimums[-1]}.")
        return self.minimums[-1]
