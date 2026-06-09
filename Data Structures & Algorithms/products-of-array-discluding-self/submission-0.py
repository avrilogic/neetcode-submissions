import math

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        s = len(nums)
        res = [1] * s
        
        left_product = 1
        right_product = 1
        
        for i in range(s):
            res[i] *= left_product
            left_product *= nums[i]
            
            res[s - 1 - i] *= right_product
            right_product *= nums[s - 1 - i]
            
        return res