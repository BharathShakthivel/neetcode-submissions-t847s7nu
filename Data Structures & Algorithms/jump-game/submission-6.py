class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # Recursive DFS  
        # Complexity	Analysis
        # Time	O(2ⁿ) upper bound
        # Space	O(n) recursion stack
        n = len(nums)
        memo = {}

        def dfs(index):
            if index in memo:
                return memo[index]
            
            if index >= (n-1):
                return True
            
            for j in range(nums[index]):
                if dfs(index+j+1):
                    memo[index] = True
                    return True
            memo[index]=False
            return False
                    
        if dfs(0):
            return True
        return False