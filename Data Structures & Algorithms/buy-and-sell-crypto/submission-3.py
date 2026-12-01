class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1
        maxP = 0

        while r < len(prices):
            profit = prices[r] - prices[l]
            
            if profit < 0:
                profit = 0
                l = r
                r = l + 1
            else:
                r += 1

            maxP = max(maxP, profit)
            
        return maxP