class Solution:
    def rob(self, nums: List[int]) -> int:
        record = {}
        def dfs(i):
            if i > len(nums) - 1:
                return 0    
            
            if i in record:
                return record[i]
            #stole
            stole = nums[i] + dfs(i + 2)
            #not stole
            nstole = dfs(i + 1)
            record[i] = max(stole, nstole)
            return record[i]
        return dfs(0)