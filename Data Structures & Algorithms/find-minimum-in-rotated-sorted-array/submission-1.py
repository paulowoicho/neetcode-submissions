class Solution:
    def findMin(self, nums: List[int]) -> int:

        for end in range(len(nums)):
            if nums[end-1] >= nums[end]:
                return nums[end]
        