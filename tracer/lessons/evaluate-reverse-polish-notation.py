LESSON = {
    "problem": 'An expression is written with each operator after its two numbers. Calculate the result. Division drops the fraction.',
    "example": '["1","2","+","3","*","4","-"]  means  ((1 + 2) × 3) - 4\nAnswer: 5',
    "hints": ['When you meet an operator, which numbers does it use?', 'It uses the two most recent results.', 'Push numbers on a stack; for an operator pop two, combine, and push the result.'],
    "slow": 'Repeatedly find the first operator, compute it and rebuild the list: O(n²).',
    "insight": 'A stack always has the two latest values on top, which are exactly the ones the next operator needs.',
    "time": 'O(n).',
    "memory": 'O(n).',
    "pattern": 'Evaluate with a stack.',
    "spot": 'Expressions, or results that combine the latest items.',
    "related": ['validate-parentheses', 'minimum-stack', 'car-fleet'],
}

ARGS = [["1", "2", "+", "3", "*", "4", "-"]]
EXPECT = 5
VIEW = {"kind": {"stack": "stack"}, "ptr": {"tokens": ["i"]}}


class Solution:
    def evalRPN(self, tokens):
        stack = []
        say("Read the tokens from left to right.")
        for i, token in enumerate(tokens):
            if token not in ("+", "-", "*", "/"):
                stack.append(int(token))
                say(f"{token} is a number, so push it.")
                continue
            b, a = stack.pop(), stack.pop()
            if token == "+":
                result = a + b
            elif token == "-":
                result = a - b
            elif token == "*":
                result = a * b
            else:
                result = int(a / b)
            stack.append(result)
            say(f"Take {a} and {b}: {a} {token} {b} = {result}. Push the result.")
        return stack[0]
