class Solution:
    def findMin(self, nums: List[int]) -> int:

        l, mid, r = 0, int(len(nums) / 2), len(nums) - 1

        if len(nums) == 1:
            return nums[0]
        
        if len(nums) == 2:
            return nums[0] if nums[0] < nums[1] else nums[1]

        if nums[l] > nums[mid]:
            return self.findMin(nums[l:mid+1])
        elif nums[r] < nums[mid]:
            return self.findMin(nums[mid:r+1])
        else:
            return self.findMin(nums[l:mid])
        