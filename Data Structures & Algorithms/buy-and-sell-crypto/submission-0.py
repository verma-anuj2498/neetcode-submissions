class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        lp = prices[0]
        bpr = 0
        cpr = 0
        for i in range(1, len(prices)):
            lp = min(lp, prices[i])
            cpr = prices[i] - lp
            bpr = max(cpr, bpr)
        
        print(bpr)
        return bpr
        