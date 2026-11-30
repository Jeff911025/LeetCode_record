class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_profit = self.maxProfit_greedy(prices)
        return max_profit

    # 方法一：單指針 / 貪婪法（最精簡版）
    # 時間複雜度: O(n) | 空間複雜度: O(1)
    def maxProfit_greedy(self, prices: list[int]) -> int:
        """
        核心思路：只追蹤歷史最低買入點 (buy)，每天直接假設今天賣出，嘗試刷新最大利潤。
        """
        max_profit = 0
        buy = 0
        for i,price in enumerate(prices):
            if price < prices[buy]:
                buy = i
            else:
                max_profit=max(max_profit,price-prices[buy])
                
        return max_profit

    # 方法二：雙指針 / 狀態追蹤版（減少 max() 呼叫次數）
    # 時間複雜度: O(n) | 空間複雜度: O(1)
    def maxProfit_two_pointers(self, prices: list[int]) -> int:
        """
        核心思路：同時維護當前波段的最低買點 (buy) 與最高賣點 (sell)。
        優點：只有真正打破波段新高時才計算 max()，過濾掉中間的無效波動。
        """
        max_profit = 0
        buy = 0
        sell = 0
        for i,price in enumerate(prices):
            if price < prices[buy]:
                buy = i
                sell = i
            elif price > prices[sell]:
                sell = i
                max_profit=max(max_profit,price-prices[buy])
                
        return max_profit