# class Solution:
#     def maxProfit(self, prices: list[int]) -> int:
#         max_profit = 0
#         buy = 0
#         sell = 0
#         for i,price in enumerate(prices):
#             if price < prices[buy]:
#                 buy = i
#                 sell = i
#             elif price > prices[sell]:
#                 sell = i
#                 max_profit=max(max_profit,price-prices[buy])
                
#         return max_profit

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_profit = 0
        buy = 0
        for i,price in enumerate(prices):
            if price < prices[buy]:
                buy = i
            else:
                max_profit=max(max_profit,price-prices[buy])
                
        return max_profit