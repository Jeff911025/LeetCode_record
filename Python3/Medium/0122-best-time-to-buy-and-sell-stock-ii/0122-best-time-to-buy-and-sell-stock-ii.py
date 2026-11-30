class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        return self.maxProfit_mine(prices)

    def maxProfit_mine(self, prices: list[int]) -> int:
        profit = 0
        buy = 0
        for i,price in enumerate(prices[1:], start=1):
            if price < prices[i-1]:
                profit += (prices[i-1]-prices[buy])
                buy = i
            # elif price < prices[buy]:
            #     buy = i
        if buy != len(prices):
            profit += (prices[-1]-prices[buy])
        return profit