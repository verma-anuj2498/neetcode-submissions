LESSON = {
    "problem": 'Each number is the price on one day. Buy once and sell on a later day. What is the biggest profit? If there is none, answer 0.',
    "example": 'prices = [10, 1, 5, 6, 7, 1]\nAnswer: 6 (buy at 1, sell at 7)',
    "hints": ['If you sell today, which day should you have bought on?', 'Do you need to remember all the earlier prices?', 'Keep the lowest price so far and the best profit so far.'],
    "slow": 'Try every buy day with every later sell day: O(n²).',
    "insight": 'The best purchase for any selling day is simply the cheapest day before it, and you can keep that as you go.',
    "time": 'O(n).',
    "memory": 'O(1).',
    "pattern": 'Keep a running minimum.',
    "spot": 'A best difference where the smaller value must come first.',
    "related": ['longest-substring-without-duplicates', 'max-water-container', 'daily-temperatures'],
}

ARGS = [[10, 1, 5, 6, 7, 1]]
EXPECT = 6
VIEW = {"kind": {"prices": "bars"}, "ptr": {"prices": ["day"]}}


class Solution:
    def maxProfit(self, prices):
        lowest, best = prices[0], 0
        say(f"The cheapest price so far is {lowest}, and the profit is 0.")
        for day in range(1, len(prices)):
            lowest = min(lowest, prices[day])
            profit = prices[day] - lowest
            best = max(best, profit)
            say(f"Price {prices[day]}: selling today after buying at {lowest} gives {profit}. Best: {best}.")
        return best
