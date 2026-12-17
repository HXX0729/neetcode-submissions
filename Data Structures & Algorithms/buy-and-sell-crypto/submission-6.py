class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) == 0 or len(prices) == 1:
            return 0
        pre_min = prices[0]
        res = max(prices[1:]) - pre_min
        for i in range(len(prices)):
            if prices[i] < pre_min:
                cur_max = 0
                for j in range(i+1, len(prices)):
                    cur_max = max(cur_max, prices[j] - prices[i])
                res = max(res, cur_max)
        return res