class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        # Initialize the result array with 1s. 
        # (This array doesn't count as extra space per LeetCode rules)
        res = [1] * n
        
        # Pass 1: Calculate the product of all elements to the left of each index
        left_product = 1
        for i in range(n):
            res[i] = left_product
            left_product *= nums[i]
            
        # Pass 2: Calculate the product of all elements to the right of each index
        # and multiply it by the existing left product in the result array
        right_product = 1
        for i in range(n - 1, -1, -1):
            res[i] *= right_product
            right_product *= nums[i]
            
        return res