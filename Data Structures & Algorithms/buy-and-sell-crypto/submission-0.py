class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        profit, best = 0, prices[0]

        for num in prices:
            if num < best:
                best = num
            profit = max(profit, abs(num-best))

        return profit