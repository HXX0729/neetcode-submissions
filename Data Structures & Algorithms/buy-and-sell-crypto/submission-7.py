class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        res = 0
        pre_min = prices[0]
        for i in range(n):
            pre_min = min(pre_min, prices[i])
            res = max(res, prices[i] - pre_min)
        return res