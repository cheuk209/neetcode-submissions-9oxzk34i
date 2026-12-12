class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_entry = 100000
        max_profit = 0
        for price in prices:
            min_entry = min(min_entry, price)
            max_profit = max(max_profit, price - min_entry)
        print(min_entry, max_profit)
        return max_profit 