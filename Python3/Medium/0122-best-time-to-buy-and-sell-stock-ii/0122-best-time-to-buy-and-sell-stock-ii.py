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

    # 方法二：貪婪法 / 每日正價差累加（面試最常寫的極簡版）
    # 時間複雜度: O(n) | 空間複雜度: O(1)
    def maxProfit_greedy(self, prices: list[int]) -> int:
        """
        核心思路：把大波段拆解成「每天的小漲幅」。只要今天比昨天貴，就把價差賺進口袋。
        數學等價：(prices[3] - prices[0]) == (prices[1]-prices[0]) + (prices[2]-prices[1]) + (prices[3]-prices[2])
        """
        profit = 0
        for i in range(1, len(prices)):
            if prices[i] > prices[i - 1]:
                profit += prices[i] - prices[i - 1]
        return profit

    # 方法三：動態規劃 DP（狀態機思維，為後續進階股票題鋪路）
    # 時間複雜度: O(n) | 空間複雜度: O(1)
    def maxProfit_dp(self, prices: list[int]) -> int:
        """
        核心思路：每天結束時只有兩種狀態：「手上有股票 (hold)」或「手上沒股票 (cash)」。
        透過狀態轉移，每天都更新這兩種狀態下的最大現金流。
        """
        cash = 0              # 第 0 天不買，手頭現金為 0
        hold = -prices[0]     # 第 0 天買入，手頭現金為負的股價
        
        for price in prices[1:]:
            # 今天沒股票：可能是「昨天就沒股票」或「昨天有股票、今天賣掉」
            cash = max(cash, hold + price)
            # 今天有股票：可能是「昨天就有股票」或「昨天沒股票、今天買進」
            hold = max(hold, cash - price)
            
        return cash