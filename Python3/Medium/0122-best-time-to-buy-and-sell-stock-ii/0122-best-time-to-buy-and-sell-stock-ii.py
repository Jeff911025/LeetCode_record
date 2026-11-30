class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        return self.maxProfit_peak_valley(prices)

    # 方法一：波段高低點法（你的原始直覺版）
    # 時間複雜度: O(n) | 空間複雜度: O(1)
    def maxProfit_peak_valley(self, prices: list[int]) -> int:
        """
        核心思路：尋找每個連續上漲波段的「最低買點」與「轉折賣點」，完整吃下整段漲幅。
        """
        profit = 0
        buy = 0
        for i,price in enumerate(prices[1:], start=1):
            if price < prices[i-1]:
                profit += (prices[i-1]-prices[buy])
                buy = i
        if buy != len(prices):
            profit += (prices[-1]-prices[buy])
        return profit