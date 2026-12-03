class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        # if len(nums) == 1:
        #     return nums[0]
        # if len(nums) == 2:
        #     return max(nums[0],nums[1])
        max_product = nums[0]
        min_product = nums[0]
        res = nums[0]

        for n in range(1,len(nums)):
            # if nums[n]!=0:
                temp = max_product * nums[n]
                max_product = max(max_product * nums[n],min_product * nums[n],nums[n])
                min_product = min(temp,min_product * nums[n],nums[n])
                res = max(res,max_product)
            # else:
            #     min_product, max_product = 1,1
            #     res = 0
        return res