class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # first initialize the firt price and best profit
        maxP = 0
        minBuy =prices[0] # start with the first price as the first

        for i in prices:
            # update maxprofit
            maxP = max(maxP, (i - minBuy));
            minBuy = min(minBuy, i)

        return maxP