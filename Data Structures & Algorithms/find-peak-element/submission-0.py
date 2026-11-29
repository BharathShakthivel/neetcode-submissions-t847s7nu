class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return 0
        if len(nums) == 2:
            if nums[0] > nums[1]:
                return 0
            return 1
        if nums[0] > nums[1]:
            return 0
        elif nums[-1] > nums[-2]:
            return len(nums)-1
        
        # Time : O(n)
        # Space: O(1)
        for n in range(1,len(nums)-1):
            if nums[n-1] < nums[n] > nums[n+1]:
                return n