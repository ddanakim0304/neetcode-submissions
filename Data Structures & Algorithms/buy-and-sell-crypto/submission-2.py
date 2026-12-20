class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # find min & max where min index < max index
        # if price[r] > price[l] -> update max profit , increment r
        # else: replace l w/ r


        l = 0
        r = 1
        max_profit = 0

        while r < len(prices):
            if prices[r] >= prices[l]:
                max_profit = max(max_profit, prices[r] - prices[l])
                r += 1
            else:
                l = r
        return max_profit