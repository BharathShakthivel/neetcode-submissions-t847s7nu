class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # Brute Force - Time O(n2) Solution; Space = O(1)
        # n = len(nums)
        # max_sum = float("-inf")\
        
        # for i in range(n):
        #     cur_sum = 0
        #     for j in range(i,n):
        #         cur_sum+=nums[j]
        #         max_sum = max(max_sum,cur_sum)
        # return max_sum

        max_sum = float("-inf")
        cur_sum = 0
        for n in nums:
            cur_sum+=n
            max_sum = max(max_sum,cur_sum)
            if cur_sum<0:
                cur_sum = 0
        return max_sum