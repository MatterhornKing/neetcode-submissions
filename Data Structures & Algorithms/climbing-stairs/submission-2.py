class Solution:
    def climbStairs(self, n: int) -> int:
        memo = {}
        def dfs(n):
            if n == 1 or n == 0:
                return 1
            elif n in memo:
                return memo[n]
            elif n < 0:
                return 0
            else:
                a = dfs(n-1)
                b = dfs(n-2)
                result = a + b
                if n not in memo:
                    memo[n] = result
                return result

        #if n not in memo:
            #memo[n] = dfs(n)

        return dfs(n)