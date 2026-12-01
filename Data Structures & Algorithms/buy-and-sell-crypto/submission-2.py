class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        profit, best = 0, prices[0]

        for num in prices:
            if num < best:
                best = num
            profit = max(profit, abs(num-best))

        return profit


        #implement using two-pointers:
        #set two pointers buy, and sell  
        #update the values of buy to the first value in the list
        #update the value of sell to the next value in the list


        # buy, sell = prices[0], 0
        # profit = 0
        # for i in range(len(nums)):
        #     if i < n-1:
        #         sell = prices[i+1]
        #         if sell < buy:
        #             buy = sell
        #     profit = max(profit, abs(buy, sell))
        # return profit                









