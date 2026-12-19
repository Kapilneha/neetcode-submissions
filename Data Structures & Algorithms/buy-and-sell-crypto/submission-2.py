class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        mini = prices[0]
        max_profit = 0

        for price in prices:
            mini = min(mini, price)
            profit  = price - mini

            max_profit = max(max_profit, profit)

        return max_profit
            
            