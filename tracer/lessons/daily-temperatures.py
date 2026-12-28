LESSON = {
    "problem": 'For each day, how many days must you wait for a warmer temperature? Use 0 if it never comes.',
    "example": 'temperatures = [30, 38, 30, 36, 35, 40, 28]\nAnswer: [1, 4, 1, 2, 1, 0, 0]',
    "hints": ['Which days are still waiting for a warmer one?', 'A warm day can answer several waiting days at once. Which first?', 'Keep waiting days on a stack; a warmer day pops every colder one.'],
    "slow": 'For each day, look forward until you find a warmer one: O(n²).',
    "insight": 'Days still waiting are in falling temperature order. A new warm day settles them from the most recent backwards.',
    "time": 'O(n): each day is pushed and popped at most once.',
    "memory": 'O(n).',
    "pattern": 'Monotonic stack.',
    "spot": 'Find the next bigger or smaller element.',
    "related": ['largest-rectangle-in-histogram', 'sliding-window-maximum', 'car-fleet'],
}

ARGS = [[30, 38, 30, 36, 35, 40, 28]]
EXPECT = [1, 4, 1, 2, 1, 0, 0]
VIEW = {"kind": {"temperatures": "bars", "stack": "stack"}, "ptr": {"temperatures": ["i"], "answer": ["i", "day"]}}


class Solution:
    def dailyTemperatures(self, temperatures):
        answer = [0] * len(temperatures)
        stack = []
        say("The stack holds days that are still waiting.")
        for i, temp in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < temp:
                day = stack.pop()
                answer[day] = i - day
                say(f"{temp} is warmer than day {day}. It waited {i - day} day(s).")
            stack.append(i)
            say(f"Day {i} ({temp}) now waits for something warmer.")
        return answer
