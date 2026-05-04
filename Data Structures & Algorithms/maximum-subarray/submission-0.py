class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # nums will always be non-empty
        max_sum = nums[0]
        current_sum = 0

        for num in nums:
            # If we dip below 0, then reset
            current_sum = max(current_sum, 0)
            current_sum += num
            max_sum = max(current_sum, max_sum)
        
        return max_sum

        