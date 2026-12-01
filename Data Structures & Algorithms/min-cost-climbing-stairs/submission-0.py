class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        min_cost1 = 0
        min_cost2 = 0
        
        for i, c in enumerate(cost):
            min_cost_next = min(c + min_cost1, c + min_cost2)
            temp = min_cost1
            min_cost1 = min_cost2
            min_cost2 = min_cost_next

        return min(min_cost1, min_cost2)