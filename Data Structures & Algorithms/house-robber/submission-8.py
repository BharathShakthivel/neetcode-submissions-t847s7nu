class Solution:
    def rob(self, nums: List[int]) -> int:
        # Bottom Up Dynamic Programming
        n = len(nums)
        # if n ==1:
        #     return nums[0]
        # if n == 2:
        #     return max(nums[0],nums[1])
        # dp = [0] * n
        # dp[0] = nums[0]
        # dp[1] = max(nums[0],nums[1])
        # for i in range(2,n):
        #     dp[i] = max((dp[i-2] + nums[i]),dp[i-1])
        # return dp[n-1]

        # Using Recursion - Time - 2^n ; Space - O(n)\

        # def dfs(i):
        #     if i == 0:
        #         return nums[0]
        #     if i == 1:
        #         return max(nums[0],nums[1])
        #     return max((nums[i]+dfs(i-2)),dfs(i-1))
        # return dfs(n-1)

        # Using Dynamic Programming - Time - O(n); Space = O(1)
        if n == 1:
            return nums[0]
        if n == 2:
            return max(nums[0],nums[1])
        prev,cur = nums[0],max(nums[0],nums[1])

        for i in range(2,n):
            temp = cur
            cur = max((nums[i]+prev),cur)
            prev = temp
        return cur