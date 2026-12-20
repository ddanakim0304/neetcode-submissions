class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # brute force (O(N^2)): compare all the buying date / selling date and get max
        # find min and max where min index < max index
        
        i = 0
        j = 1
        maxP = 0
        
        while j < len(prices):
            if prices[i] < prices[j]:
                profit = prices[j] - prices[i]
                maxP = max(maxP, profit)
            else:
                i = j
            j += 1
        return maxP
