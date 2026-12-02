class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # Recursive DFS
        # Complexity	Analysis
        # Time	O(2ⁿ) upper bound
        # Space	O(n) recursion stack

        # Using Memo - Top Down Dynamic Programming
        # Metric	Complexity
        # Time	O(n²)
        # Space	O(n)
        # n = len(nums)
        # memo = {}

        # def dfs(index):
        #     if index in memo:
        #         return memo[index]
            
        #     if index >= (n-1):
        #         return True
            
        #     for j in range(nums[index]):
        #         if dfs(index+j+1):
        #             memo[index] = True
        #             return True
        #     memo[index]=False
        #     return False
                    
        # if dfs(0):
        #     return True
        # return False


        # Greedy Approach
        # n = len(nums)
        # goal = n-1

        # for i in range(n-2,-1,-1):
        #     if i + nums[i] >= goal:
        #         goal = i
        # if goal!=0:
        #     return False
        # return True
        
        # Bottom Up Dynamic Programming - Using Tabulation

        n = len(nums)
        dp = [False] * n
        dp[0] = True
        for num in range(n):
            if dp[num] == True:     
                for i in range(nums[num]):

                    if (num + i+1) <= (n-1): 
                        dp[num+i+1] = True
            else:
                continue

        return dp[-1]
