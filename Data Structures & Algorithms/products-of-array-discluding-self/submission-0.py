class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        res = [1 for _ in nums]
        # Forward pass
        prefix = 1
        for idx, num in enumerate(nums):
            res[idx] = prefix
            prefix = prefix * num
        
        # Backwards pass
        postfix = 1
        for idx, num in enumerate(nums[::-1]):
            res_idx = len(nums) - idx - 1
            res[res_idx] = postfix * res[res_idx]
            postfix = postfix * num
        
        return res

        