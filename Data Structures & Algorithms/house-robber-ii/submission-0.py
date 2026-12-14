class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        if n == 2:
            return max(nums[0],nums[1])
        
        prev,cur_1 = nums[0],max(nums[0],nums[1])

        for i in range(2,n-1):
            temp = cur_1
            cur_1 = max((nums[i]+prev),cur_1)
            prev = temp
        

        prev,cur_2 = nums[1],max(nums[1],nums[2])

        for i in range(3,n):
            temp = cur_2
            cur_2 = max((nums[i]+prev),cur_2)
            prev = temp
        return max(cur_1,cur_2)