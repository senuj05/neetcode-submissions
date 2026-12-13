class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # profit = 0

        # for i in range(1, len(prices)):
        #     if prices[i] > prices[i-1]:
        #         profit += price[i] - prices[i-1]
        # return profit


        profit = 0

        for i in range(1, len(prices)):
            if prices[i] > prices[i - 1]:           # price went up?
                profit += prices[i] - prices[i - 1] # grab that gain
            
        return profit


# for each day:
#     if price went up today:
#         add thats days gain to your profit
#     else:
#         add nothing