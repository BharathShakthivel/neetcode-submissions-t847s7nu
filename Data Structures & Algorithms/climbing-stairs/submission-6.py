class Solution:
    def climbStairs(self, n: int) -> int:

        # def dfs(x):
        #     if x == 1:
        #         return 1
        #     if x == 2:
        #         return 2
        #     return dfs(x-1) + dfs(x-2)
        # return dfs(n)
        
        # memo = {}
        # memo[0] = 0
        # memo[1] = 1
        # memo[2] = 2
        
        # def dfs(x):
        #     if x in memo:
        #         return memo[x]
        #     memo[x] =  dfs(x-1) + dfs(x-2)
        #     return memo[x]
        # return dfs(n)
        
        
        memo = [-1] * n
        
        def dfs(i):
            if i >=n:
                return i == n
            if memo[i] != -1:
                return memo[i]

            memo[i] = dfs(i+1) + dfs(i+2)
            return memo[i]
        return dfs(0)