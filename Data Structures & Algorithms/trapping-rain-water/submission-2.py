class Solution:
    def trap(self, height: List[int]) -> int:
        left_highest = [0] * len(height)
        right_highest = [0] * len(height)
        for l in range(1, len(height)):
            left_highest[l] = max(height[l-1], left_highest[l-1])
        for r in range(len(height) - 2, -1, -1):
            right_highest[r] = max(height[r+1], right_highest[r+1])
        
        acc = 0
        for h in range(len(height)):
            cur_water = min(left_highest[h], right_highest[h]) - height[h]
            if cur_water < 0:
                cur_water = 0
            acc += cur_water
        return acc


        