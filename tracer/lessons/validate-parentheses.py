LESSON = {
    "problem": 'The text contains only brackets: ( ) [ ] { }. Is every bracket closed by the right kind, in the right order?',
    "example": '"([{}])"  →  True\n"(]"      →  False',
    "hints": ['Which opening bracket must the next closing bracket match?', 'The most recently opened one closes first. Which structure works like that?', 'Push opening brackets on a stack; on a closing one, the top must match.'],
    "slow": 'Keep deleting neighbouring pairs like () until nothing changes: O(n²).',
    "insight": 'Brackets close in the reverse order of opening, which is exactly how a stack behaves.',
    "time": 'O(n).',
    "memory": 'O(n) for the stack.',
    "pattern": 'Matching with a stack.',
    "spot": 'Nested things that must close in reverse order.',
    "related": ['minimum-stack', 'evaluate-reverse-polish-notation', 'daily-temperatures'],
}

ARGS = ["([{}])"]
EXPECT = True
VIEW = {"kind": {"stack": "stack"}, "ptr": {"s": ["i"]}}


class Solution:
    def isValid(self, s):
        pairs = {")": "(", "]": "[", "}": "{"}
        stack = []
        say("The stack remembers brackets that are still open.")
        for i, char in enumerate(s):
            if char not in pairs:
                stack.append(char)
                say(f"\"{char}\" opens, so push it.")
                continue
            if not stack or stack[-1] != pairs[char]:
                say(f"\"{char}\" does not match the latest open bracket. Invalid.")
                return False
            stack.pop()
            say(f"\"{char}\" matches the top, so pop it.")
        say("Valid only if nothing is left open.")
        return not stack
