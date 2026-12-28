LESSON = {
    "problem": 'Cars drive towards a target on a one-lane road. A faster car that catches up cannot pass, so they travel on together as a fleet. How many fleets arrive?',
    "example": 'target = 10, positions = [4, 1, 0, 7], speeds = [2, 2, 1, 1]\nAnswer: 3',
    "hints": ['Which car can never be blocked by another?', 'Work out when each car would arrive if the road were empty.', 'Go from the car nearest the target backwards. A later arrival time starts a new fleet.'],
    "slow": 'Simulate the road moment by moment and merge cars as they meet. It is fiddly and slow.',
    "insight": 'Compare arrival times from front to back. If a car behind would arrive no later than the fleet ahead, it joins it; otherwise it leads a new fleet.',
    "time": 'O(n log n) for sorting.',
    "memory": 'O(n).',
    "pattern": 'Sort, then use a stack.',
    "spot": 'Items that merge when one catches another.',
    "related": ['daily-temperatures', 'evaluate-reverse-polish-notation', 'largest-rectangle-in-histogram'],
}

ARGS = [10, [4, 1, 0, 7], [2, 2, 1, 1]]
EXPECT = 3
VIEW = {"kind": {"fleets": "stack"}}


class Solution:
    def carFleet(self, target, position, speed):
        cars = sorted(zip(position, speed), reverse=True)
        fleets = []
        say("Order the cars from nearest to the target to farthest.")
        for place, pace in cars:
            time = (target - place) / pace
            say(f"The car at {place} with speed {pace} needs {time:g} hours on an empty road.")
            if fleets and time <= fleets[-1]:
                say("It would catch the fleet ahead, so it joins it.")
                continue
            fleets.append(time)
            say("It cannot catch any fleet ahead, so it starts its own.")
        return len(fleets)
